// Run via run.ps1. Uses checked UInt64 arithmetic, with a step guard.
// Array indices are root labels, not probabilities.
using System;
using System.Collections.Generic;
using System.Globalization;

public static class Collatz103 {
  static readonly int[] Roots={47,143,142,214,322,484,430,646,970,1456,274,412};
  static readonly int[] Stem={103,206,137,91,182,121,242,161,107,71,364,728,485,323,215};
  static readonly int[] U={161,484,485,486,1456,1460,1461,4384,4392,4394,13184};
  static readonly int[] Coef={0,20,40,0,17,10,0,5,34};
  static readonly int[] Cut={4614,10000,100000,1000000,10000000,100000000,1000000000};
  static double W(ulong x) {return Coef[x%9]/(21.0*x);}
  static ulong T(ulong x) {return (x&1)==0?x/2:checked(3*x+1)/2;}
  static void Need(bool b) { if(!b) throw new Exception("Verification failed"); }
  // Compare fractions by integer products, never by rounded percentages.
  static long[] lo={1,1,1},hi={0,1,1};
  static void Check(long n,long a,long d) {
    if(a*lo[1]<d*lo[0])lo=new long[]{a,d,n};
    if(a*hi[1]>d*hi[0])hi=new long[]{a,d,n};
  }
  // State codes: 1 misses 103, 2..13 hit one specified root, 14 on the stem,
  // high roots cause a diagnostic stop, so a completed run certifies no leap.
  public static void Run(int limit) {
    Need(limit>=4614 && limit<=1000000000);
    CultureInfo.CurrentCulture=CultureInfo.InvariantCulture;
    const int H=1<<23;
    byte[] memo=new byte[H];
    memo[1]=memo[2]=1;
    for(int i=0;i<Roots.Length;i++)memo[Roots[i]]=(byte)(2+i);
    foreach(int v in Stem)memo[v]=14;
    var low=new HashSet<int>();
    var layer=new List<int>{103};
    for(int j=0;j<8;j++){
      var next=new List<int>();
      foreach(int v in layer){ Need(low.Add(v)); next.Add(2*v);if(v%3==2)next.Add((2*v-1)/3); }
      if(j<7)layer=next;
    }
    layer.Sort();Need(low.Count==36 && String.Join(",",layer)==String.Join(",",U));
    // For 2^25 <= x < 10^10 the next ten steps stay above the small roots
    // and below 161*2^32. Parities are determined by the ten low bits.
    ulong[] factor=new ulong[1024],rem=new ulong[1024];
    for(int i=0;i<1024;i++){
      ulong x=(ulong)i,v=1;
      for(int j=0;j<10;j++){if((x&1)>0)v*=3; x=T(x);}
      factor[i]=v; rem[i]=x;
    }
    double fa=W(47)+W(143),fb=0;
    for(int j=2;j<12;j++)fb+=W((ulong)Roots[j]);
    foreach(int u in U)fb-=W((ulong)u<<32);
    Console.WriteLine("# Q0_pct="+(100*fa/(fa+fb)).ToString("F10"));
    Console.WriteLine("N,D,A,A161,A485,percent,low,leaps,flux_A,flux_rest,flux_ratio_pct,B"+String.Join(",B",Roots)+",stem");
    long[] c=new long[17]; long shortCount=0;
    int ic=0,start=100000;
    for(int n=3;n<=limit;n++){
      ulong x=(ulong)n;int it=0;byte z=0;
      while(x>=H || memo[x]==0){
        if(++it>10000)throw new Exception("step guard");
        if(x>=(1UL<<25) && x<10000000000UL){
          int r=(int)(x&1023);x=factor[r]*(x>>10)+rem[r];
        } else {
          if(x>=(161UL<<32) && (x&4294967295UL)==0 && Array.BinarySearch(U,(int)(x>>32))>=0) {
            // Such a hit cannot be a singleton for any allowed limit.
            throw new Exception("High root at start "+n+" via "+x+"; use the general Python routine");
          }
          x=T(x);
        }
      }
      z=memo[x];
      if(n<H)memo[n]=z;
      c[z]++;
      if(n<=13184 && low.Contains(n))shortCount++;
      if(z>=2 && z<=13 && n%3==2) {
        // delta(n)=w(2n)+w(p)-w(n)=w(p)-3/(3p+1) for a live odd p.
        ulong p=(2UL*(ulong)n-1)/3;
        if(p%3!=0) {
          double delta=W(p)-1.5/n;
          if(z<=3)fa+=delta;else fb+=delta;
        }
      }
      long a1=c[2]+(n>=142?1:0),a2=c[3]+(n>=430?1:0);
      long a=a1+a2, d=n-2-c[1]-shortCount;
      if(n>=start)Check(n,a,d);
      if(n==Cut[ic] || n==limit) {
        if(n==4614)Need(d==1337 && a1==851 && a2==303);
        if(n==100000)Need(d==30193 && a1==18482 && a2==7351);
        if(n==1000000)Need(d==305695 && a1==187848 && a2==73727);
        if(n==10000000)Need(d==3051439 && a1==1873356 && a2==733027);
        Console.WriteLine(n+","+d+","+a+","+a1+","+a2+","+(100.0*a/d).ToString("F9")+","+shortCount+",0,"+
          fa.ToString("G15")+","+fb.ToString("G15")+","+(100*fa/(fa+fb)).ToString("F9")+","+String.Join(",",new ArraySegment<long>(c,2,13)));
        if(n>=10*start) {
          Console.WriteLine("# range "+start+".."+n+" min A,D,N="+String.Join(",",lo)+" max A,D,N="+String.Join(",",hi));
          lo=new long[]{a,d,n};hi=new long[]{a,d,n};start=n;
        }
        ic++;
      }
    }
  }
}
