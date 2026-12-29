param(
    [long[]]$Limits = @(100000,1000000,10000000,100000000,1000000000,10000000000),
    [int]$Threads = 3
)
$ErrorActionPreference = 'Stop'
Add-Type -CompilerOptions '/optimize' -TypeDefinition @'
using System;
using System.Numerics;
using System.IO;
using System.Threading.Tasks;
using System.Diagnostics;
public static class Visit103 {
    const int Gate=1<<16, H=1<<24, K=10;
    static readonly int[] U={161,484,485,486,1456,1460,1461,4384,4392,4394,13184};
    static readonly ushort[] memo=new ushort[H];
    static readonly ulong[] mult=new ulong[1<<K], add=new ulong[1<<K];
    static ulong T(ulong x) => (x&1)==0 ? x>>1 : checked(3*x+1)>>1;
    static void Screen(ulong x){
        if((x&0xffffffffUL)==0 && Array.BinarySearch(U,(int)(x>>32))>=0)
            throw new Exception("High exclusion encountered at "+x);
    }
    static Visit103(){
        for(int i=0;i<(1<<K);i++){
            ulong a=1,x=(ulong)i;
            for(int j=0;j<K;j++){if((x&1)==1)a*=3; x=T(x);}
            mult[i]=a; add[i]=x;
        }
        for(int i=1;i<Gate;i++)memo[i]=(ushort)i;
        for(int i=Gate;i<H;i++) memo[i]=First((ulong)i);
    }
    static ushort First(ulong x){
        int guard=0;
        while (x>=H || memo[x]==0) {
            if(++guard>10000)throw new Exception("step guard");
            // At least Gate up to and including step K-1.
            if(x>=(Gate<<(K-1)) && x<(1UL<<57)){
                int i=(int)x&((1<<K)-1);
                ulong y=mult[i]*(x>>K)+add[i];
                // A visit to 2^32 u would leave >=32-K trailing zeros.
                if((y&((1UL<<(32-K))-1))==0){
                    for(int j=0;j<K;j++){ Screen(x); x=T(x); }
                    if(x!=y) throw new Exception("jump");
                }
                x=y;
            } else {Screen(x); x=T(x);}
        }
        return memo[x];
    }
    public static void Scan(long limit,int threads,string file){
        if(limit<Gate || limit>100000000000L || threads<1)throw new ArgumentException();
        var watch=Stopwatch.StartNew();
        ulong N=(ulong)limit;
        var bins=new long[Gate];
        // Starts with odd part < Gate. Above the gate they descend by halving.
        for(int x=3;x<Gate;x++){
            bins[x]=1;
            if(x>=Gate/2)bins[x]+=BitOperations.Log2(N/(ulong)x);
        }
        // Group all other starts by odd part, then by first visit below Gate.
        var po=new ParallelOptions{MaxDegreeOfParallelism=threads};
        const int chunk=1<<21;
        Parallel.For(0L,(limit-Gate+chunk-1)/chunk,po,()=>new long[Gate],
            (i, state, local)=>{
                ulong start=(ulong)(Gate+chunk*i);
                ulong last=Math.Min(N,start+chunk-1);
                int m=BitOperations.Log2(N/start)+1;
                for(ulong n=start+1;n<=last;n+=2){
                    if(n>(N>>(m-1)))m--;
                    local[First(n)]+=m;
                }
                return local;
            },local=>{lock(bins){for(int x=0;x<Gate;x++)bins[x]+=local[x];}});
        long sum=0;
        for(int i=3;i<Gate;i++)sum+=bins[i];
        if(sum!=limit-2)throw new Exception("total");
        // Count every visited target below Gate. Follow each first entrance
        // to 1, including intermediate excursions above the gate.
        var counts=new long[Gate];
        for(int i=3;i<Gate;i++) {
            int k=0;
            for(ulong x=(ulong)i;x>1;x=T(x)){
                if(++k>10000)throw new Exception("termination");
                Screen(x);
                if(x<Gate)counts[x]+=bins[i];
            }
        }
        using(var f=new BinaryWriter(File.Create(file)))
            foreach(var z in counts)f.Write(z);
        long a=counts[47]+counts[143]+2,d=counts[103]-36;
        Console.WriteLine("N={0}  A={1}  D={2}  {3:F9}%  high=0  {4:F2}s",limit,a,d,100.0*a/d,watch.Elapsed.TotalSeconds);
    }
}
'@
foreach ($n in $Limits) {
    [Visit103]::Scan($n,$Threads,(Join-Path $PSScriptRoot "visits-$n.bin"))
}
