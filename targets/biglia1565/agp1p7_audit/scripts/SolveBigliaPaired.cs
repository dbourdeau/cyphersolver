using System;
using System.Collections.Generic;
using System.Diagnostics;
using System.IO;
using System.Linq;
using System.Text;
using System.Threading.Tasks;

// Fast multi-core Simulated Annealing solver for 1565 Papal 10-Digit Paired-Letter Cipher
// ("Cifra a dieci numeri", 2 letters per digit 0-9, Nulla = 00 word separator, dotted Sinonimi).
class SolveBigliaPaired
{
    const string ALPHABET = "abcdefghilmnopqrstuvz"; // 21 Italian letters
    static int[] charToAlpha = new int[128];

    struct DictEntry
    {
        public byte[] letters; // indices 0..20 into ALPHABET
        public double weight;
        public string word;
    }

    static DictEntry[] dict;
    static Dictionary<string, double> wordWeights = new Dictionary<string, double>();

    // Observed cipher tokens (undotted, len >= 3)
    struct TokEntry
    {
        public ulong sig;
        public int len;
        public int count;
        public string raw;
    }

    static TokEntry[] realTokens;
    static int[] obsDigitCounts = new int[10];
    static int[] obsEndCounts = new int[10];
    static int totalTokDigits = 0;

    static string RemoveDoubles(string w)
    {
        var sb = new StringBuilder(w.Length);
        char prev = '\0';
        foreach (char c in w)
        {
            if (c != prev) sb.Append(c);
            prev = c;
        }
        return sb.ToString();
    }

    static void InitAlphabet()
    {
        for (int i = 0; i < 128; i++) charToAlpha[i] = -1;
        for (int i = 0; i < ALPHABET.Length; i++) charToAlpha[ALPHABET[i]] = i;
        charToAlpha['j'] = charToAlpha['i'];
        charToAlpha['k'] = charToAlpha['c'];
        charToAlpha['w'] = charToAlpha['v'];
        charToAlpha['y'] = charToAlpha['i'];
        charToAlpha['x'] = charToAlpha['s'];
    }

    static void LoadDictionary(string wordsPath, bool noDoubles)
    {
        var extra = new[] {
            "imperatore", "maesta", "cesarea", "signoria", "illustrissima", "reverendissimo",
            "cardinale", "borromeo", "delfino", "dolfino", "vienna", "roma", "germania",
            "turco", "dieta", "augusta", "ungheria", "transilvania", "lettere", "aviso",
            "negotio", "papa", "pontefice", "concilio", "luterani", "catholici", "heretici",
            "ottobre", "novembre", "decembre", "genaro", "gennaio", "et", "che", "non",
            "per", "con", "sua", "suo", "suoi", "qual", "quale", "quali", "questo", "questa",
            "quello", "quella", "molto", "tutto", "tutti", "tutte", "ogni", "altro", "altra",
            "sempre", "ancora", "havere", "haver", "essere", "esser", "fatto", "detto", "scritto",
            "commendone", "massimiliano", "piu", "gia", "giorni", "messe", "prima", "secondo",
            "nuntio", "ambasciatore", "principe", "principi", "duchi", "sassonia", "vescovato"
        };

        var rawMap = new Dictionary<string, double>();
        foreach (var line in File.ReadLines(wordsPath, Encoding.UTF8))
        {
            var parts = line.Split('\t');
            if (parts.Length < 2) continue;
            string w = parts[0].Trim().ToLowerInvariant();
            if (noDoubles) w = RemoveDoubles(w);
            int freq;
            if (!int.TryParse(parts[1], out freq)) freq = 1;
            double wt = Math.Log(freq + 2.0);
            if (!rawMap.ContainsKey(w) || rawMap[w] < wt) rawMap[w] = wt;
        }
        foreach (var ew in extra)
        {
            string w = noDoubles ? RemoveDoubles(ew) : ew;
            if (!rawMap.ContainsKey(w)) rawMap[w] = 5.5;
            else rawMap[w] = Math.Max(rawMap[w], 5.5);
        }

        var list = new List<DictEntry>();
        foreach (var kv in rawMap)
        {
            if (kv.Key.Length < 3 || kv.Key.Length > 14) continue;
            var arr = new byte[kv.Key.Length];
            bool ok = true;
            for (int i = 0; i < kv.Key.Length; i++)
            {
                int idx = kv.Key[i] < 128 ? charToAlpha[kv.Key[i]] : -1;
                if (idx < 0) { ok = false; break; }
                arr[i] = (byte)idx;
            }
            if (ok)
            {
                list.Add(new DictEntry { letters = arr, weight = kv.Value, word = kv.Key });
                wordWeights[kv.Key] = kv.Value;
            }
        }
        dict = list.ToArray();
    }

    static ulong PackDigits(string s)
    {
        ulong v = ((ulong)s.Length) << 56;
        for (int i = 0; i < s.Length; i++)
            v |= ((ulong)(s[i] - '0')) << (4 * i);
        return v;
    }

    static void PrepareTokens(IEnumerable<string> tokens)
    {
        var counts = new Dictionary<string, int>();
        Array.Clear(obsDigitCounts, 0, 10);
        Array.Clear(obsEndCounts, 0, 10);
        totalTokDigits = 0;

        foreach (var raw in tokens)
        {
            if (raw.Contains("'")) continue; // skip dotted Sinonimi for letter-pair search
            if (raw.Length < 3 || raw.Length > 14) continue;
            int cnt; counts.TryGetValue(raw, out cnt);
            counts[raw] = cnt + 1;
            foreach (char c in raw) { obsDigitCounts[c - '0']++; totalTokDigits++; }
            obsEndCounts[raw[raw.Length - 1] - '0']++;
        }

        realTokens = counts.Select(kv => new TokEntry
        {
            sig = PackDigits(kv.Key),
            len = kv.Key.Length,
            count = kv.Value,
            raw = kv.Key
        }).ToArray();
    }

    // Open-addressed hash table for fast evaluation (size 32768, power of 2)
    const int HT_SIZE = 32768;
    const int HT_MASK = HT_SIZE - 1;

    static double Evaluate(int[] digitOf, ulong[] htKeys, float[] htVals, int[] htStamp, int stamp)
    {
        // 1. Insert all dictionary words into fast open-addressed table
        for (int i = 0; i < dict.Length; i++)
        {
            var letters = dict[i].letters;
            int len = letters.Length;
            ulong sig = ((ulong)len) << 56;
            for (int j = 0; j < len; j++)
            {
                sig |= ((ulong)digitOf[letters[j]]) << (4 * j);
            }
            int slot = (int)((sig ^ (sig >> 17) ^ (sig >> 33)) & HT_MASK);
            while (htStamp[slot] == stamp && htKeys[slot] != sig)
            {
                slot = (slot + 1) & HT_MASK;
            }
            if (htStamp[slot] != stamp)
            {
                htStamp[slot] = stamp;
                htKeys[slot] = sig;
                htVals[slot] = (float)dict[i].weight;
            }
            else if (dict[i].weight > htVals[slot])
            {
                htVals[slot] = (float)dict[i].weight;
            }
        }

        // 2. Score all observed ciphertext tokens
        double score = 0;
        for (int i = 0; i < realTokens.Length; i++)
        {
            ulong sig = realTokens[i].sig;
            int slot = (int)((sig ^ (sig >> 17) ^ (sig >> 33)) & HT_MASK);
            bool hit = false;
            while (htStamp[slot] == stamp)
            {
                if (htKeys[slot] == sig) { hit = true; break; }
                slot = (slot + 1) & HT_MASK;
            }
            if (hit)
            {
                int len = realTokens[i].len;
                score += realTokens[i].count * (Math.Pow(len, 1.45) + 0.6 * htVals[slot]);
            }
        }

        // 3. Soft balance penalty (prefer ~2 letters per digit, penalize >3 or 0 letters on a digit)
        int[] dcnt = new int[10];
        for (int i = 0; i < ALPHABET.Length; i++) dcnt[digitOf[i]]++;
        for (int d = 0; d < 10; d++)
        {
            if (dcnt[d] == 0) score -= 25.0;
            else if (dcnt[d] == 1) score -= 3.0;
            else if (dcnt[d] == 3) score -= 1.5;
            else if (dcnt[d] >= 4) score -= 12.0 * (dcnt[d] - 3);
        }

        // 4. Enforce empirical ending constraint: digits with 0 observed endings cannot hold {a,e,i,o}
        int[] vowels = { 0, 4, 8, 13 }; // a, e, i, o
        foreach (int v in vowels)
        {
            int d = digitOf[v];
            if (obsEndCounts[d] == 0) score -= 35.0;
        }

        return score;
    }

    static Tuple<double, int[]> RunSA(int iters, int threads, int seedBase = 100)
    {
        object lk = new object();
        double globalBest = -1e18;
        int[] globalMap = null;

        Parallel.For(0, threads, tid =>
        {
            var rng = new Random(seedBase + tid * 131);
            int[] map = new int[ALPHABET.Length];
            // Initialize roughly 2 letters per digit
            var initDigits = new List<int>();
            for (int d = 0; d < 10; d++) { initDigits.Add(d); initDigits.Add(d); }
            initDigits.Add(rng.Next(10));
            for (int i = initDigits.Count - 1; i > 0; i--)
            {
                int j = rng.Next(i + 1);
                int tmp = initDigits[i]; initDigits[i] = initDigits[j]; initDigits[j] = tmp;
            }
            for (int i = 0; i < map.Length; i++) map[i] = initDigits[i];

            var htKeys = new ulong[HT_SIZE];
            var htVals = new float[HT_SIZE];
            var htStamp = new int[HT_SIZE];
            int stamp = 1;

            double cur = Evaluate(map, htKeys, htVals, htStamp, stamp++);
            double best = cur;
            int[] bestMap = (int[])map.Clone();

            double tStart = 18.0, tEnd = 0.2;
            for (int step = 0; step < iters; step++)
            {
                double temp = tStart * Math.Pow(tEnd / tStart, (double)step / iters);
                if (rng.Next(100) < 65)
                {
                    // Swap two letters' digits
                    int a = rng.Next(map.Length);
                    int b = rng.Next(map.Length);
                    if (map[a] == map[b]) continue;
                    int ta = map[a], tb = map[b];
                    map[a] = tb; map[b] = ta;
                    double nxt = Evaluate(map, htKeys, htVals, htStamp, stamp++);
                    if (nxt >= cur || rng.NextDouble() < Math.Exp((nxt - cur) / temp))
                    {
                        cur = nxt;
                        if (nxt > best) { best = nxt; bestMap = (int[])map.Clone(); }
                    }
                    else { map[a] = ta; map[b] = tb; }
                }
                else
                {
                    // Move one letter to another digit
                    int a = rng.Next(map.Length);
                    int oldD = map[a];
                    int newD = rng.Next(10);
                    if (oldD == newD) continue;
                    map[a] = newD;
                    double nxt = Evaluate(map, htKeys, htVals, htStamp, stamp++);
                    if (nxt >= cur || rng.NextDouble() < Math.Exp((nxt - cur) / temp))
                    {
                        cur = nxt;
                        if (nxt > best) { best = nxt; bestMap = (int[])map.Clone(); }
                    }
                    else { map[a] = oldD; }
                }
            }

            lock (lk)
            {
                if (best > globalBest)
                {
                    globalBest = best;
                    globalMap = bestMap;
                }
            }
        });

        return Tuple.Create(globalBest, globalMap);
    }

    static void PrintMapping(int[] map)
    {
        for (int d = 0; d < 10; d++)
        {
            var ls = new List<char>();
            for (int i = 0; i < ALPHABET.Length; i++)
                if (map[i] == d) ls.Add(ALPHABET[i]);
            Console.WriteLine("  Digit {0} (obs={1,3}, end={2,3}): {3}", d, obsDigitCounts[d], obsEndCounts[d], string.Join(",", ls));
        }
    }

    static void PrintHitStats(int[] map)
    {
        var sigToWords = new Dictionary<ulong, List<string>>();
        foreach (var d in dict)
        {
            ulong sig = ((ulong)d.letters.Length) << 56;
            for (int j = 0; j < d.letters.Length; j++)
                sig |= ((ulong)map[d.letters[j]]) << (4 * j);
            List<string> lst;
            if (!sigToWords.TryGetValue(sig, out lst)) { lst = new List<string>(); sigToWords[sig] = lst; }
            lst.Add(d.word);
        }
        int totalToks = 0, hitToks = 0;
        int uniqHit = 0;
        foreach (var t in realTokens)
        {
            totalToks += t.count;
            if (sigToWords.ContainsKey(t.sig)) { hitToks += t.count; uniqHit++; }
        }
        Console.WriteLine("Token Dict Hits (len>=3, undotted): {0}/{1} ({2:F1}%), unique {3}/{4} ({5:F1}%)",
            hitToks, totalToks, 100.0 * hitToks / Math.Max(1, totalToks),
            uniqHit, realTokens.Length, 100.0 * uniqHit / Math.Max(1, realTokens.Length));

        // Print top 25 matched tokens with their top candidate words
        Console.WriteLine("Top matched tokens:");
        foreach (var t in realTokens.OrderByDescending(x => x.count * x.len).Take(25))
        {
            List<string> cands;
            if (sigToWords.TryGetValue(t.sig, out cands))
            {
                var topCands = cands.OrderByDescending(w => wordWeights[w]).Take(4);
                Console.WriteLine("  {0,-12} (x{1,2}) -> {2}", t.raw, t.count, string.Join(" / ", topCands));
            }
            else
            {
                Console.WriteLine("  {0,-12} (x{1,2}) -> [NO HIT]", t.raw, t.count);
            }
        }
    }

    static void RunControl()
    {
        Console.WriteLine("=== SYNTHETIC CONTROL (Meister Key 26: 1565 San Sisto) ===");
        // al=8, es=1, im=4, ot=3, un=2, bg=5, cp=6, df=7, rz=9, qh=0 (20+1 letters)
        int[] gt = new int[ALPHABET.Length];
        var pairs = new Dictionary<char, int> {
            {'a',8}, {'l',8}, {'e',1}, {'s',1}, {'i',4}, {'m',4}, {'o',3}, {'t',3},
            {'u',2}, {'n',2}, {'b',5}, {'g',5}, {'c',6}, {'p',6}, {'d',7}, {'f',7},
            {'r',9}, {'z',9}, {'q',0}, {'v',0}, {'h',0}
        };
        for (int i = 0; i < ALPHABET.Length; i++) gt[i] = pairs[ALPHABET[i]];

        var rng = new Random(42);
        var sampleWords = dict.OrderByDescending(x => x.weight).Take(400).ToArray();
        var enc = new List<string>();
        for (int i = 0; i < 450; i++)
        {
            var w = sampleWords[rng.Next(sampleWords.Length)];
            var sb = new StringBuilder();
            foreach (byte b in w.letters) sb.Append(gt[b]);
            enc.Add(sb.ToString());
        }
        PrepareTokens(enc);
        var sw = Stopwatch.StartNew();
        var res = RunSA(150000, 8, 777);
        sw.Stop();
        int match = 0;
        for (int i = 0; i < ALPHABET.Length; i++) if (res.Item2[i] == gt[i]) match++;
        Console.WriteLine("Control finished in {0:F1}s | Score={1:F1} | Recovered {2}/{3} letters ({4:F1}%)",
            sw.Elapsed.TotalSeconds, res.Item1, match, ALPHABET.Length, 100.0 * match / ALPHABET.Length);
        PrintMapping(res.Item2);
    }

    static string FindFile(string[] candidateDirs, string relPath)
    {
        foreach (var d in candidateDirs)
        {
            if (string.IsNullOrEmpty(d)) continue;
            string p = Path.GetFullPath(Path.Combine(d, relPath));
            if (File.Exists(p)) return p;
        }
        throw new FileNotFoundException("Could not locate " + relPath + "; run from agp1p7_audit/ or agp1p7_audit/scripts/ or pass --dir <path>.");
    }

    static void Main(string[] args)
    {
        InitAlphabet();
        string exeDir = Path.GetDirectoryName(System.Reflection.Assembly.GetExecutingAssembly().Location);
        string cwd = Directory.GetCurrentDirectory();
        string explicitDir = null;
        for (int i = 0; i < args.Length - 1; i++)
            if (args[i] == "--dir") explicitDir = args[i + 1];

        var dirs = new[] {
            explicitDir,
            string.IsNullOrEmpty(explicitDir) ? null : Path.Combine(explicitDir, "scripts"),
            cwd,
            Path.Combine(cwd, "scripts"),
            Path.GetFullPath(Path.Combine(cwd, "..")),
            exeDir,
            string.IsNullOrEmpty(exeDir) ? null : Path.Combine(exeDir, "scripts"),
            string.IsNullOrEmpty(exeDir) ? null : Path.GetFullPath(Path.Combine(exeDir, ".."))
        };

        string wordsPath = FindFile(dirs, "it_words.txt");
        bool noDoubles = args.Contains("--nodoubles");
        bool isControl = args.Contains("--control");
        LoadDictionary(wordsPath, noDoubles);

        if (isControl)
        {
            RunControl();
            return;
        }

        string l1Path = FindFile(dirs, "letter1_transcription.txt");
        string l2Path = FindFile(dirs, "letter2_transcription.txt");

        // Fit strictly on fol. 7r (lines 1-27 + 33-45) and fol. 7v (lines 1-23),
        // keeping fol. 6v (first 45 non-comment lines of letter1_transcription.txt) held out.
        var lines = new List<string>();
        var l1All = File.ReadAllLines(l1Path, Encoding.UTF8)
            .Select(l => l.Trim().TrimStart('\uFEFF'))
            .Where(l => l.Length > 0 && !l.StartsWith("#"))
            .ToList();
        for (int i = 45; i < l1All.Count; i++) lines.Add(l1All[i]);
        foreach (var l in File.ReadAllLines(l2Path, Encoding.UTF8))
        {
            var t = l.Trim().TrimStart('\uFEFF');
            if (t.Length > 0 && !t.StartsWith("#")) lines.Add(t);
        }
        string stream = string.Join("", lines);
        var tokens = stream.Split(new[] { "00" }, StringSplitOptions.RemoveEmptyEntries);
        PrepareTokens(tokens);

        Console.WriteLine("=== REAL BIGLIA c.7r+c.7v (noDoubles={0}, uniqueTok={1}, totalOcc={2}) ===",
            noDoubles, realTokens.Length, realTokens.Sum(x => x.count));
        var sw = Stopwatch.StartNew();
        var res = RunSA(250000, 12, 2026);
        sw.Stop();
        Console.WriteLine("Finished in {0:F1}s | BestScore={1:F1}", sw.Elapsed.TotalSeconds, res.Item1);
        PrintMapping(res.Item2);
        PrintHitStats(res.Item2);
    }
}
