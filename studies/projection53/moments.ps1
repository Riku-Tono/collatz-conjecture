#requires -Version 7.4
# Rescan every start and compare all integer moments in memory.
$ErrorActionPreference = 'Stop'
Add-Type -CompilerOptions '/optimize' -TypeDefinition @'
using System;
using System.Diagnostics;
using System.IO;

public static class Moments53 {
    const int H = 1 << 24, J = 13, U = 1 << J, B = 4096;
    static byte[] hit = new byte[H];
    static ulong[] mul = new ulong[U], add = new ulong[U];
    static ulong T(ulong x) => ((x & 1) == 0) ? x >> 1 : checked(3*x + 1) >> 1;

    static void Init() {
        hit[103] = 1;
        for (int n = 3; n < H; n++) {
            if (n == 103) continue;
            int step = 0;
            ulong x = (ulong)n;
            do {
                x = T(x);
                if (++step >= 2000) throw new Exception("Step limit for " + n);
            } while (x >= (ulong)n && x != 103);
            hit[n] = hit[x];
        }
        for (int j = 0; j < U; j++) {
            ulong x = (ulong)j, a = 1;
            for (int k = 0; k < J; k++) {
                if ((x & 1) == 1) a *= 3;
                x = T(x);
            }
            mul[j] = a;
            add[j] = x;
        }
    }

    static bool Visit(ulong x) {
        int t = 0;
        while (x >= H) {
            if (++t >= 2000) throw new Exception("Jump limit");
            if (x >= (1UL << 55)) {
                x = T(x);
                continue;
            }
            // All intermediate states >= H / U = 2048. None can be 103.
            int r = (int)(x & (U - 1));
            x = checked(mul[r]*(x >> J) + add[r]);
        }
        return hit[x] == 1;
    }

    struct Sum {
        public long n, a, b;
        public Int128 c, d;
        public void Acc(long e) {
            checked {
                long f = e * e;
                n++;
                a += e;
                b += f;
                c += f * e;
                d += (Int128)f * f;
            }
        }
        public override string ToString() {
            return FormattableString.Invariant($"{n},{a},{b},{c},{d}");
        }
    }

    public static void Run(string file) {
        var t = Stopwatch.StartNew();
        Init();
        using var f = new StreamReader(file);
        if (f.ReadLine() != "k,j,F0,F1,F2,F3,F4,G0,G1,G2,G3,G4")
            throw new Exception("Unexpected header");
        for (int k = 15; k <= 29; k++) {
            int w = (1 << k) / B, count = 0;
            for (int j = 0; j < (k == 29 ? B/2 : B); j++) {
                int lo = (1 << k) + w*j, mid = lo + w/2;
                var A = new Sum();
                var G = new Sum();
                for (int n = lo + 1; n <= lo + w; n++) {
                    if (!Visit((ulong)n)) continue;
                    A.Acc(n - mid);
                    if (n % 3 == 2) G.Acc(n - mid);
                }
                count += (int)A.n;
                if (f.ReadLine() != k + "," + j + "," + A + "," + G)
                    throw new Exception("Moment mismatch in cell " + k + "," + j);
            }
            Console.WriteLine(k + " " + count + " " + t.Elapsed);
        }
        if (f.ReadLine() != null) throw new Exception("Additional rows");
        Console.WriteLine("PASS: all 59,392 cells match the forward scan.");
    }
}
'@
[Moments53]::Run((Join-Path $PSScriptRoot 'moments.csv'))
