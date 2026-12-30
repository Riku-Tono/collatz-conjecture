using System;
using System.IO;
using System.Globalization;
using System.Collections.Generic;
using System.Threading.Tasks;

// Counts all target visits. No start is counted twice for any one t.
public static class FamilyCount {
 const int K=11,H=1<<24,B=1<<20;
 static readonly int[] Off={47,143,142,214,322,484,430,646,970,1456,274,412};
 static readonly int[] Step={18432,55296,55296,82944,124416,186624,165888,248832,373248,559872,104976,157464};
 static readonly long[] Cuts={1000000,10000000,100000000,500000000,1000000000,2000000000,5000000000,10000000000,20000000000};
 static readonly int[] Quota={100,300,1000,3000,10000,30000,100000,300000,1000000};
 static readonly int[] Scale={10,30,100,300,1000,3000,10000,30000,100000,300000,1000000};
 static ulong T(ulong x){return (x&1)==0?x/2:checked(3*x+1)/2;}
 static uint Hash(ulong x){return (uint)(x%33554393UL);}
 static int[] factor=new int[1<<K], rem=new int[1<<K];
 static ulong[] roots;static ushort[] follow;
 static ushort[] memo=new ushort[H];
 static uint[] possible=new uint[1<<20];
 static Dictionary<ulong,ushort> src=new Dictionary<ulong,ushort>();
 static void Need(bool test) {if(!test)throw new Exception("Invariant failed");}
 static int ID(int t,int j){return 1+t*12+j;}
 static ushort First(ulong x,ulong limit) {
    int k=0;
    while(x>=limit) {
      uint h=Hash(x);
      if((possible[h>>5]&(1u<<(int)h))!=0) {
         ushort z;if(src.TryGetValue(x,out z))return z;
      }
      int r=(int)(x&((1<<K)-1));
      x=checked((x>>K)*(ulong)factor[r]+(ulong)rem[r]);
      if(++k>2048)throw new Exception("step bound");
    }
    return memo[x];
 }
 static void Prepare(int top){
   var all=new Dictionary<ulong,ushort>();
   int size=12*(top+1)+1; Need(size<65535);
   roots=new ulong[size];follow=new ushort[size];
   for(int t=0;t<=top;t++){
    for(int j=0;j<12;j++){
      int i=ID(t,j); ulong x=(ulong)Off[j]+(ulong)t*(ulong)Step[j];
      roots[i]=x;all.Add(x,(ushort)i);
      int d=0;
      while(x!=(103UL+39366UL*(ulong)t)){x=T(x);Need(++d<=10);}
      if(j<2)Need(d==10);
    }
   }
   for(int i=1;i<size;i++){
      ulong x=T(roots[i]);int steps=0;
      while(x>1){
        ushort z;
        if(all.TryGetValue(x,out z)){
          Need((z-1)/12!=(i-1)/12);if(follow[i]==0)follow[i]=z;
        }
        x=T(x);Need(++steps<10000);
      }
   }
   // Multi-source BFS to distance K-1. Min distance gives the first label.
   src.EnsureCapacity(1000000);
   var wave=new List<ulong>();
   foreach(var kv in all){src.Add(kv.Key,kv.Value);wave.Add(kv.Key);}
   for(int depth=1;depth<K;depth++){
      var next=new List<ulong>();
      foreach(ulong v in wave){
        ushort z=src[v]; ulong d=2*v;
        if(src.TryAdd(d,z))next.Add(d);
        if(v%3==2 && src.TryAdd((d-1)/3,z))next.Add((d-1)/3);
      }
      wave=next;
   }
   foreach(ulong x in src.Keys){uint h=Hash(x);possible[h>>5]|=1u<<(int)h;}
   for(int i=0;i<(1<<K);i++){
      ulong x=(ulong)i;int a=1;
      for(int j=0;j<K;j++){if((x&1)!=0)a*=3;x=T(x);}
      factor[i]=a;rem[i]=(int)x;
   }
   // Use exact one-step recurrence for small seeds (a K-step block can pass 1).
   for(int n=3;n<H;n++){
      ulong x=(ulong)n;ushort z=0;int it=0;
      while(x>=(ulong)n){
        if(all.TryGetValue(x,out z))break;
        x=T(x);Need(++it<10000);
      }
      memo[n]=z>0?z:memo[x];
   }
   Console.WriteLine("Block table: "+src.Count+" marked, seed cache complete");
 }
 static void Row(StreamWriter f,string kind,long arg,int t,long n,long[] counts){
   f.Write(kind+","+arg+","+t+","+n);
   for(int j=0;j<12;j++)f.Write(","+counts[ID(t,j)]);
   f.WriteLine();
 }
 public static void Run(int top,long end,string path,int workers) {
    CultureInfo.CurrentCulture=CultureInfo.InvariantCulture;
    var watch=System.Diagnostics.Stopwatch.StartNew();
    Prepare(top);
    var events=new SortedSet<long>();var at=new Dictionary<long,List<int>>();
    foreach(long c in Cuts)if(c<=end)events.Add(c);events.Add(end);
    for(int t=0;t<=top;t++)foreach(long m in Scale) {
       long n=(103L+39366L*t)*m;if(n>end)continue;
       events.Add(n);
       if(!at.ContainsKey(n))at[n]=new List<int>();
       at[n].Add(t);
    }
    long[] count=new long[roots.Length];
    int[] quota=new int[top+1],level=new int[top+1];
    for(int t=0;t<=top;t++)quota[t]=Quota[0];
    var labels=new ushort[B];
    var opt=new ParallelOptions(){MaxDegreeOfParallelism=workers};
    using(var f=new StreamWriter(path,false,new System.Text.UTF8Encoding(false))){
     f.WriteLine("kind,argument,t,N,B47,B143,B142,B214,B322,B484,B430,B646,B970,B1456,B274,B412");
     var it=events.GetEnumerator();it.MoveNext();long next=it.Current;
     for(long start=3;start<=end;start+=B){
       int length=(int)Math.Min(B,end-start+1);
       if(start+length<=H)Array.Copy(memo,(int)start,labels,0,length);
       else Parallel.For(0,(length+4095)/4096,opt,b=>{
          int endi=Math.Min(length,(b+1)*4096);
          for(int i=b*4096;i<endi;i++)labels[i]=First((ulong)(start+i),H);
       });
       int offset=0;
       while(offset<length){
         int right=(int)Math.Min((long)length,next-start+1);
         for(int i=offset;i<right;i++){
           int z=labels[i];
           while(z!=0){
             count[z]++;int t=(z-1)/12;
             if(level[t]<Quota.Length && --quota[t]==0){
                long m=Quota[level[t]];
                Row(f,"equal",m,t,start+i,count);
                if(++level[t]<Quota.Length)quota[t]=Quota[level[t]]-(int)m;
                else quota[t]=int.MaxValue;
             }
             z=follow[z];
           }
         }
         offset=right;
         if(start+right-1==next){
           if(Array.IndexOf(Cuts,next)>=0 || next==end){
             for(int t=0;t<=top;t++)Row(f,"fixed",next,t,next,count);
             f.Flush();Console.WriteLine("N="+next+" sec="+watch.Elapsed.TotalSeconds.ToString("F1")+" counts0="+count[1]+","+count[2]);
           }
           if(at.ContainsKey(next))foreach(int t in at[next])Row(f,"scale",next/(103L+39366L*t),t,next,count);
           if(!it.MoveNext())break;
           next=it.Current;
         }
       }
     }
    }
 }
}
