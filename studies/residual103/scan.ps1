#requires -Version 7.4
param([int]$Workers=4)
$ErrorActionPreference='Stop'
Add-Type -CompilerOptions '/optimize' -TypeDefinition @"
using System;
using System.Numerics;
using System.IO;
using System.Threading.Tasks;
using System.Diagnostics;
using System.Collections.Generic;
public static class Defect103 {
  const int K=23, H=1<<23, J=14, R=256;
  static ushort[] memo=new ushort[H];
  static ulong[] jump=new ulong[1<<J];
  static ulong[][] add=new ulong[K+1][], mul=new ulong[K+1][];
  static int[][] copies=new int[K+1][];
  static ulong T(ulong x)=>(x&1)==0?x>>1:checked(x*3+1)>>1;
  static void Need(bool b){if(!b)throw new Exception("failed check");}
  static void Init(){
    for(int i=1;i<R;i++)memo[i]=(ushort)i;
    for(int i=R;i<H;i++){
      ulong x=(ulong)i;int steps=0;
      do {x=T(x);Need(++steps<2000);}while(x>=(ulong)i);
      memo[i]=memo[x];
    }
    for(int i=0;i<jump.Length;i++) {
      ulong u=(ulong)i,a=1;
      for(int z=0;z<J;z++){if((u&1)==1)a*=3;u=T(u);}
      jump[i]=(a<<32)|u;
    }
    // Compose one further step for both choices of the next input bit.
    // The input 2^k*q+b maps to 3^h*q+r. Keep the multiplicity of (h,r).
    var prev=new (ulong key,int m)[]{(0,1)};
    for(int k=0;k<=K;k++){
      int ng=prev.Length;
      var a=mul[k]=new ulong[ng]; var b=add[k]=new ulong[ng];var c=copies[k]=new int[ng];
      var nxt=new (ulong key,int m)[k<K?2*ng:0];int count=0;
      for(int j=0;j<ng;j++){
        ulong h=prev[j].key>>48, r=prev[j].key&((1UL<<48)-1);
        ulong s=1;for(ulong l=0;l<h;l++)s*=3;
        a[j]=s;b[j]=r;c[j]=prev[j].m;count+=c[j];
        if(k<K)for(int bit=0;bit<=1;bit++){
          ulong x=r+(ulong)bit*s,y=T(x); Need(y<(1UL<<48));
          nxt[2*j+bit]=(((h+(x&1))<<48)|y,c[j]);
        }
      }
      Need(count==(1<<k));if(k==K)break;
      Array.Sort(nxt,(l,r)=>l.key.CompareTo(r.key));
      int p=0;
      foreach(var val in nxt) {
        if(p>0 && nxt[p-1].key==val.key)nxt[p-1].m+=val.m;
        else nxt[p++]=val;
      }
      Array.Resize(ref nxt,p);prev=nxt;
    }
    Need(prev.Length==1689686);
  }
  // With x>=2^23 every state through jump step 13 is >=1024.
  // For x<2^55, (x+1)(3/2)^14 < 2^64.
  static ushort Label(ulong x){
    int t=0;
    while(x>=H){
      if(++t>2048)throw new Exception("step limit");
      if(x>=1UL<<55){
        UInt128 big=x;
        do {big=(big&1)==0?big>>1:checked(big*3+1)>>1;Need(++t<2048);}while(big>=1UL<<55);
        x=(ulong)big;
      } else {
        ulong j=jump[(int)x&((1<<J)-1)];
        x=(j>>32)*(x>>J)+(uint)j;
      }
    }
    return memo[x];
  }
  static long[] Window(ulong lo,ulong hi){
    Need(lo>=R && hi<=150000000000UL && hi>lo);
    long[] bins=new long[R/2];
    ulong x=lo+1;
    while(x<=hi){
      int k=Math.Min(K,Math.Min(BitOperations.TrailingZeroCount(x),BitOperations.Log2(hi-x+1)));
      // Even repeated halving cannot enter [1,R) before the last step.
      k=Math.Min(k,1+BitOperations.Log2(x/R));
      Need(k==0 || x>>(k-1)>=R);
      ulong q=x>>k; var a=mul[k];var b=add[k];var m=copies[k];
      for(int i=0;i<a.Length;i++){
        ulong s=a[i]*q+b[i];bins[Label(s)-R/2]+=m[i];
      }
      x+=1UL<<k;
    }
    long count=0;foreach(long v in bins)count+=v;Need(count==(long)(hi-lo));return bins;
  }
  static void Octave(int workers,ulong L,int M,string path,Stopwatch watch){
    var edges=new SortedSet<ulong>();var pts=new ulong[M+1];
    for(int i=0;i<=M;i++){
      var e=pts[i]=(ulong)Math.Round((L/2)*Math.Pow(2,(double)i/M));
      for(ulong t=1;t<=3;t++)edges.Add(t*e);
    }
    var e2=new ulong[edges.Count];edges.CopyTo(e2);
    var parts=new long[e2.Length-1][];
    var opt=new ParallelOptions{MaxDegreeOfParallelism=workers};
    int done=0;
    Parallel.For(0,parts.Length,opt,i=>{
      parts[i]=Window(e2[i],e2[i+1]);int z=System.Threading.Interlocked.Increment(ref done);
      if(z%250==0)Console.WriteLine(L+" "+z+"/"+parts.Length+" "+watch.Elapsed);
    });
    using(var f=new BinaryWriter(File.Create(Path.Combine(path,"raw-"+L+".bin")))){
      f.Write(L);f.Write(M);foreach(var e in pts)f.Write(e);
      f.Write(e2.Length);foreach(var e in e2)f.Write(e);
      foreach(var b in parts)foreach(long n in b)f.Write(n);
    }
    Console.WriteLine("Complete "+L+" "+M+" "+watch.Elapsed);
  }
  public static void Run(int workers,string path){
    var watch=Stopwatch.StartNew();Init();
    Octave(workers,50000000000UL,288,path,watch);
  }
}
"@
[Defect103]::Run($Workers,$PSScriptRoot)
