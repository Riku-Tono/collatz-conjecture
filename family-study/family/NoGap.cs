// Independent exclusion test. A path visiting 2^32*u has a checkpoint y
// 0..10 steps later with 2^22 | y and y*2^l=2^32*u for some l in [0,10].
// Check the final checkpoint as well as all checkpoints before descent.
using System;
using System.Threading.Tasks;
using System.Collections.Generic;
public static class NoGap {
 const int K=11,M=1<<K;
 public static void Run(int top,ulong end,int workers) {
    if(end>=161UL<<32)throw new ArgumentException();
    var U=new HashSet<ulong>();
    for(int t=0;t<=top;t++){
      var a=new List<ulong>{103+39366UL*(ulong)t};
      for(int i=0;i<7;i++){
        var b=new List<ulong>();
        foreach(ulong r in a){b.Add(2*r); if(r%3==2)b.Add((2*r-1)/3);}
        a=b;
      }
      foreach(ulong r in a) U.Add(r);
    }
    ulong[] f=new ulong[M],g=new ulong[M];
    for(int i=0;i<M;i++){
      ulong a=(ulong)i,b=1;
      for(int k=0;k<K;k++){if((a&1)>0){a=3*a+1;b*=3;}a/=2;}
      f[i]=b;g[i]=a;
    }
    Parallel.For(0,M,new ParallelOptions{MaxDegreeOfParallelism=workers},i=>{
      ulong p=f[i], q=g[i];
      for(ulong n=(ulong)i;n<=end;n+=M){
        if(n<3)continue;
        ulong x=checked((n>>K)*p+q);
        // T^j(n) <= (3/2)^10(n+1)-1 < 161*2^32, j<=10, n<=10^10.
        // If already descending, this and all later starts in this residue are safe.
        if(x<n && p<M && end<=10000000000UL)break;
        int j=0;ulong prev=n;
        while(true){
          if((x&4194303UL)==0 && x>=(161UL<<22)){
            for(int l=0;l<=10;l++){
              int bits=32-l;
              if((x>>bits<<bits)==x && U.Contains(x>>bits))
                {
                  ulong v=prev;
                  for(int a=0;a<K;a++){
                     v=(v&1)==0?v/2:checked(3*v+1)/2;
                     if((v&4294967295UL)==0 && U.Contains(v>>32))
                        throw new Exception("High exclusion: n="+n+" state="+v);
                  }
                }
            }
          }
          if(x<n)break;
          if(++j>2048)throw new Exception("step bound");
          prev=x; int r=(int)(x&(M-1)); x=checked((x>>K)*f[r]+g[r]);
        }
      }
    });
    Console.WriteLine("No high exclusions: t=0.."+top+", n=3.."+end);
 }
}