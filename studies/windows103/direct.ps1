#requires -Version 7.4
# Write a new file beside this script. The reference CSV is never overwritten.
param([int]$Workers=4,[long]$Limit=100000000000)
$ErrorActionPreference="Stop"
Add-Type -CompilerOptions '/optimize' -TypeDefinition @'
using System;
using System.Collections.Generic;
using System.IO;
using System.Threading.Tasks;
using System.Diagnostics;
using System.Globalization;

// Exact visit counts. All inputs 0..N participate; 0,1,2 hit none of our targets.
public static class WindowScan103 {
  const int K=23, Block=1<<K, H=1<<24, J=11;
  static int[] low={47,143,274,142,214,322,412,430,484,646,970,1456,
                   103,31,125,6101,10844,7229,667,95,1525,182,242,728,2711,2855};
  static int[] U={161,484,485,486,1456,1460,1461,4384,4392,4394,13184};
  static List<ulong> targets=new List<ulong>{0};
  static byte[] memo=new byte[H];
  static ulong[] tab=new ulong[1<<J];
  static int[] copies;
  static ulong[] slope,offset;
  static int groups;
  static void Need(bool b){if(!b)throw new Exception("check failed");}
  static ulong T(ulong x)=> (x&1)==0? x/2 : checked(3*x+1)/2;
  static byte High(ulong x){
    if((x&0xffffffff)==0){
      int j=Array.IndexOf(U,(int)(x>>32));
      if(j>=0)return (byte)(1+low.Length+j);
    }
    return 0;
  }
  static void Prepare(){
    // Allow consecutive runs from one PowerShell session.
    groups=0;
    targets.Clear();
    targets.Add(0);
    Array.Clear(memo);
    foreach(int r in low){memo[r]=(byte)targets.Count;targets.Add((ulong)r);}
    foreach(int u in U)targets.Add((ulong)u<<32);
    for(int n=3;n<H;n++){
      if(memo[n]!=0)continue;
      ulong x=(ulong)n; byte id=0; int k=0;
      do{
        x=T(x); Need(++k<10000);
        if(x<10845 && x>=(ulong)n && (id=memo[x])>0)break;
        if(x>=(161UL<<32) && (id=High(x))>0)break;
      }while(x>=(ulong)n);
      memo[n]=id>0?id:memo[x];
    }
    for(int i=0;i<tab.Length;i++){
      ulong a=1,x=(ulong)i;
      for(int j=0;j<J;j++){if((x&1)!=0)a*=3;x=T(x);}
      Need(a<(1UL<<32)&&x<(1UL<<32));
      tab[i]=(a<<32)+x;
    }
    // Sort exact affine maps by (number of odd steps, constant term).
    var key=new ulong[Block];
    for(int i=0;i<Block;i++){
      ulong x=(ulong)i; int h=0;
      for(int j=0;j<K;j++){h+=(int)(x&1);x=T(x);}
      Need(x<(1UL<<40));key[i]=((ulong)h<<40)+x;
    }
    Array.Sort(key);
    for(int i=0;i<Block;i++)if(i==0||key[i]!=key[i-1])groups++;
    copies=new int[groups];slope=new ulong[groups];offset=new ulong[groups];
    int g=-1;
    for(int i=0;i<Block;i++){
      if(i==0||key[i]!=key[i-1]){
        g++;ulong a=1;
        for(int k=0;k<(int)(key[i]>>40);k++)a*=3;
        slope[g]=a;offset[g]=key[i]&((1UL<<40)-1);
      }
      copies[g]++;
    }
  }
  static byte Label(ulong x){
    int k=0;
    while(x>=H){
      if(++k>4096)throw new Exception("step guard");
      if(x>=(1UL<<57)){
        // High targets are <2^57. Keep excursions, even above 2^64.
        UInt128 big=x;
        do{
          big=(big&1)==0? big>>1 : checked(3*big+1)>>1;
          if(++k>4096)throw new Exception("128-bit step guard");
        }while(big>=(1UL<<57));
        x=(ulong)big;continue;
      }
      ulong a=tab[(int)x&2047];
      ulong y=(a>>32)*(x>>J)+(uint)a;
      // A visit to a multiple of 2^32 would leave >=21 zeros.
      if((y&2097151UL)==0){
        for(int j=0;j<J;j++){
          byte h=High(x);if(h>0)return h;
          x=T(x);
        }
        Need(x==y);
      }
      x=y;
    }
    return memo[x];
  }
  // Count target visits at times 0..K-1. No pruning at N during recursion.
  static long Prefix(ulong x,ulong n,int left){
    // Any point reachable from n<=10^11 in <=22 steps has
    // x+1 <= (n+1)*(3/2)^22 < 10^15.
    if(x>1000000000000000UL)return 0;
    long v=x<=n?1:0;
    if(left>1){
      v+=Prefix(checked(x*2),n,left-1);
      if(x%3==2)v+=Prefix((x*2-1)/3,n,left-1);
    }
    return v;
  }
  static long[] Visits(long[] bins,ulong n){
    long[] count=new long[targets.Count];long size=0;
    foreach(long m in bins)size+=m;
    Need(size==(long)n+1);
    for(int j=1;j<targets.Count;j++){
      ulong r=targets[j];
      count[j]+=Prefix(r,n,K);
      int k=0;
      for(ulong x=r;x>1;x=T(x)){
        int i=targets.IndexOf(x);
        if(i>=1)count[i]+=bins[j];
        Need(++k<10000);
      }
    }
    return count;
  }
  public static void Run(int workers,long end,string file){
    Need(workers>=1&&end>=100000&&end<=100000000000L);
    CultureInfo.CurrentCulture=CultureInfo.InvariantCulture;
    var timer=Stopwatch.StartNew();Prepare();
    var op=new ParallelOptions{MaxDegreeOfParallelism=workers};
    Console.WriteLine("Maps: "+groups+" time "+timer.Elapsed.TotalSeconds);
    var bins=new long[targets.Count];
    var stops=new SortedSet<long>{100000,10000000,100000000,1000000000,10000000000,
                                   20000000000,25000000000,30000000000,40000000000,
                                   50000000000,60000000000,70000000000,75000000000,
                                   80000000000,90000000000,100000000000,end};
    long done=0;
    using(var f=new StreamWriter(new FileStream(file,FileMode.CreateNew,FileAccess.Write))){
      f.WriteLine("N,D,A,high,B"+String.Join(",B",low)+",J"+String.Join(",J",U));
      foreach(long stop in stops){
        if(stop>end)break;
        long full=(stop+1)/Block;
        Parallel.For(done,full,op,()=>new long[targets.Count],(q,state,b)=>{
          var a=slope;var r=offset;var c=copies;
          for(int i=0;i<groups;i++)b[Label(a[i]*(ulong)q+r[i])]+=c[i];
          return b;
        },b=>{lock(bins){for(int i=0;i<bins.Length;i++)bins[i]+=b[i];}});
        done=full;
        var all=(long[])bins.Clone();
        for(ulong x=(ulong)(done*Block);x<=(ulong)stop;x++){
          ulong y=x;for(int k=0;k<K;k++)y=T(y);
          all[Label(y)]++;
        }
        var z=Visits(all,(ulong)stop);long sum=0,hi=0;
        for(int i=1;i<=12;i++)sum+=z[i];
        for(int i=low.Length+1;i<z.Length;i++)hi+=z[i];
        Need(sum+15==z[13]);Need(z[22]==z[23]+z[24]+3);
        long d=z[13]-36-hi, aCount=z[1]+z[2]+2;
        if(stop==100000)Need(d==30193&&aCount==25833);
        if(stop==1000000000)Need(d==304516032&&aCount==259947327);
        if(stop==10000000000)Need(d==3045402097&&aCount==2599644586);
        f.WriteLine(stop+","+d+","+aCount+","+hi+","+String.Join(",",new ArraySegment<long>(z,1,z.Length-1)));
        f.Flush();
        Console.WriteLine("N={0} D={1} A={2} high={3} pct={4:F9}  {5:F1}s",stop,d,aCount,hi,100.0*aCount/d,timer.Elapsed.TotalSeconds);
      }
    }
  }
}
'@
$file=Join-Path $PSScriptRoot "rerun-$Limit.csv"
if (Test-Path -LiteralPath $file) { throw "Output already exists: $file" }
[WindowScan103]::Run($Workers,$Limit,$file)
