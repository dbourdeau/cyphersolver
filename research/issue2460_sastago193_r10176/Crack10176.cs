using System;
using System.Collections.Generic;
using System.Diagnostics;
using System.IO;
using System.Linq;
using System.Threading.Tasks;

namespace Decode10176
{
    public class Crack10176
    {
        static readonly double[] ESP_FREQ = {
            0.125, 0.015, 0.045, 0.055, 0.135, 0.008, 0.012, 0.012, 0.062, 0.005,
            0.000, 0.052, 0.030, 0.070, 0.088, 0.025, 0.015, 0.068, 0.078, 0.045,
            0.042, 0.012, 0.000, 0.002, 0.012, 0.007
        };

        static float[] LoadFloats(string path, int n)
        {
            byte[] b = File.ReadAllBytes(path);
            float[] a = new float[n];
            Buffer.BlockCopy(b, 0, a, 0, b.Length);
            return a;
        }

        static double Eval(int[] seq, int[] map, float[] tri, float[] quad, double freqWeight)
        {
            double sc = 0;
            int p0 = -1, p1 = -1, p2 = -1;
            int[] cnt = new int[26];
            int valid = 0, nulls = 0;
            for (int i = 0; i < seq.Length; i++)
            {
                int tok = seq[i];
                if (tok < 0) { p0 = -1; p1 = -1; p2 = -1; continue; }
                int ch = map[tok];
                if (ch == 26) { nulls++; continue; }
                cnt[ch]++; valid++;
                if (p1 >= 0) sc += 0.35 * tri[(p1 * 26 + p2) * 26 + ch];
                if (p0 >= 0) sc += quad[((p0 * 26 + p1) * 26 + p2) * 26 + ch];
                p0 = p1; p1 = p2; p2 = ch;
            }
            if (valid < 600) return -1e9;
            double l1 = 0, inv = 1.0 / valid;
            for (int c = 0; c < 26; c++) l1 += Math.Abs(cnt[c] * inv - ESP_FREQ[c]);
            return sc - freqWeight * valid * l1 - nulls * 14.5;
        }

        public static void Main(string[] args)
        {
            string inputFile = args.Length > 0 ? args[0] : "decode_10176_v1_blind.txt";
            string lmDir = args.Length > 1 ? args[1] : ".";
            float[] tri = LoadFloats(Path.Combine(lmDir, "esp_tri.bin"), 17576);
            float[] quad = LoadFloats(Path.Combine(lmDir, "esp_quad.bin"), 456976);

            var toks = File.ReadAllText(inputFile).Split(new[] { ' ', '\r', '\n', '\t' }, StringSplitOptions.RemoveEmptyEntries);
            var symToId = new Dictionary<string, int>();
            var idToSym = new List<string>();
            int[] seq = new int[toks.Length];
            int realCount = 0;
            for (int i = 0; i < toks.Length; i++)
            {
                if (toks[i] == "*") { seq[i] = -1; continue; }
                int id;
                if (!symToId.TryGetValue(toks[i], out id)) { id = idToSym.Count; symToId[toks[i]] = id; idToSym.Add(toks[i]); }
                seq[i] = id; realCount++;
            }
            int S = idToSym.Count;
            int[] freq = new int[S]; foreach (int x in seq) if (x >= 0) freq[x]++;
            double ioc = 0; for (int i = 0; i < S; i++) ioc += freq[i] * (freq[i] - 1);
            ioc /= (realCount * (realCount - 1.0));
            Console.WriteLine(string.Format("DECODE 10176 ({0}): N={1} tokens, S={2} unique symbols, IoC={3:F4}", Path.GetFileName(inputFile), realCount, S, ioc));

            int idZ = symToId["Z"], idH = symToId["H#"], idH3 = symToId["H3"];
            foreach (bool allowNull in new[] { false, true })
            {
                int maxVal = allowNull ? 27 : 26;
                double bestAll = -1e18; int[] bestMap = null; object lk = new object();
                var sw = Stopwatch.StartNew();
                Parallel.For(0, 96, r =>
                {
                    var rng = new Random(10000 + r * 7919 + (allowNull ? 100000 : 0));
                    int[] map = new int[S];
                    for (int i = 0; i < S; i++) map[i] = rng.Next(26);
                    map[idZ] = 'Q' - 'A'; map[idH] = 'U' - 'A'; map[idH3] = 'U' - 'A';
                    double cur = Eval(seq, map, tri, quad, 3.5);
                    double best = cur; int[] bmap = (int[])map.Clone();
                    int steps = 400000; double T0 = 35.0, T1 = 0.25, lr = Math.Log(T1 / T0);
                    for (int s = 0; s < steps; s++)
                    {
                        double T = T0 * Math.Exp(lr * s / steps);
                        if (rng.Next(100) < 75)
                        {
                            int sym = rng.Next(S);
                            if (sym == idZ || sym == idH || sym == idH3) continue;
                            int oldv = map[sym], newv = rng.Next(maxVal);
                            if (newv == oldv) continue;
                            map[sym] = newv;
                            double nsc = Eval(seq, map, tri, quad, 3.5);
                            if (nsc >= cur || rng.NextDouble() < Math.Exp((nsc - cur) / T)) { cur = nsc; if (cur > best) { best = cur; bmap = (int[])map.Clone(); } }
                            else map[sym] = oldv;
                        }
                        else
                        {
                            int s1 = rng.Next(S), s2 = rng.Next(S);
                            if (s1 == s2 || s1 == idZ || s2 == idZ || s1 == idH || s2 == idH || s1 == idH3 || s2 == idH3 || map[s1] == map[s2]) continue;
                            int tmp = map[s1]; map[s1] = map[s2]; map[s2] = tmp;
                            double nsc = Eval(seq, map, tri, quad, 3.5);
                            if (nsc >= cur || rng.NextDouble() < Math.Exp((nsc - cur) / T)) { cur = nsc; if (cur > best) { best = cur; bmap = (int[])map.Clone(); } }
                            else { tmp = map[s1]; map[s1] = map[s2]; map[s2] = tmp; }
                        }
                    }
                    lock (lk) { if (best > bestAll) { bestAll = best; bestMap = bmap; } }
                });
                sw.Stop();
                var sb = new System.Text.StringBuilder();
                foreach (int x in seq)
                {
                    if (x < 0) sb.Append(" | ");
                    else if (bestMap[x] < 26) sb.Append((char)('A' + bestMap[x]));
                }
                string pt = sb.ToString();
                Console.WriteLine(string.Format("\n=== [FULL 55 LINES ({0}ch) | allowNull={1}] ({2:F1}s) BEST={3:F1} ({4:F3}/ch) ===", realCount, allowNull, sw.Elapsed.TotalSeconds, bestAll, bestAll / realCount));
                for (int off = 0; off < pt.Length; off += 100)
                    Console.WriteLine("  " + pt.Substring(off, Math.Min(100, pt.Length - off)));
                var kp = Enumerable.Range(0, S).OrderByDescending(i => freq[i])
                    .Select(i => idToSym[i] + "=" + (bestMap[i] == 26 ? "*" : ((char)('A' + bestMap[i])).ToString()));
                Console.WriteLine("  KEY: " + string.Join(" ", kp));
            }
        }
    }
}
