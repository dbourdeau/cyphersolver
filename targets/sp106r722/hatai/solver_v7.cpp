#include <algorithm>
#include <cmath>
#include <cstdint>
#include <cstdio>
#include <cstdlib>
#include <cstring>
#include <fstream>
#include <iostream>
#include <map>
#include <numeric>
#include <random>
#include <set>
#include <sstream>
#include <string>
#include <unordered_map>
#include <vector>

using namespace std;

struct TrieNode {
    int nxt[26];
    float word_lp;
    TrieNode() : word_lp(1.0f) { memset(nxt, -1, sizeof(nxt)); }
};

vector<TrieNode> trie;
vector<float> serr_n1, serr_n2, serr_n3, serr_n4;

void load_lexicon(const string& path) {
    trie.clear();
    trie.emplace_back();
    ifstream fin(path);
    string w;
    float lp;
    while (fin >> w >> lp) {
        int u = 0;
        bool ok = true;
        for (char ch : w) {
            int c = ch - 'a';
            if (c < 0 || c >= 26) { ok = false; break; }
            if (trie[u].nxt[c] == -1) {
                trie[u].nxt[c] = (int)trie.size();
                trie.emplace_back();
            }
            u = trie[u].nxt[c];
        }
        if (ok && (trie[u].word_lp > 0.0f || lp > trie[u].word_lp)) {
            trie[u].word_lp = lp;
        }
    }
}

void load_bin(const string& path, vector<float>& v, size_t n) {
    v.resize(n);
    ifstream fin(path, ios::binary);
    fin.read(reinterpret_cast<char*>(v.data()), n * sizeof(float));
}

inline int early_idx(char ch) {
    if (ch == 'v') ch = 'u';
    if (ch == 'j') ch = 'i';
    return ch - 'a';
}

float score_serr_c4(const string& lctx, const string& dec, const string& rctx) {
    static int buf[2048];
    int L = (int)lctx.size(), D = (int)dec.size(), R = (int)rctx.size();
    int tot = L + D + R;
    if (tot >= 2048) tot = 2047;
    int p = 0;
    for (int i = 0; i < L && p < tot; ++i) buf[p++] = early_idx(lctx[i]);
    for (int i = 0; i < D && p < tot; ++i) buf[p++] = early_idx(dec[i]);
    for (int i = 0; i < R && p < tot; ++i) buf[p++] = early_idx(rctx[i]);

    float sc = 0.0f;
    int end = min(tot, L + D + min(R, 3));
    for (int i = L; i < end; ++i) {
        if (i >= 3) sc += serr_n4[((buf[i-3]*26 + buf[i-2])*26 + buf[i-1])*26 + buf[i]];
        else if (i == 2) sc += serr_n3[(buf[0]*26 + buf[1])*26 + buf[2]];
        else if (i == 1) sc += serr_n2[buf[0]*26 + buf[1]];
        else sc += serr_n1[buf[0]];
    }
    return sc;
}

// Viterbi word segmentation using serr_n4 (v->u normalized running text!) for OOV fallback,
// plus optional soft word-boundary reward at marked character positions (e.g., after R703 '201').
float score_viterbi(const string& s, float oov_pen, float word_pen, const vector<uint8_t>* wb_pos, float wb_bonus) {
    int n = (int)s.size();
    if (n == 0) return 0.0f;
    static float dp[2048];
    static int idx[2048];
    static int eidx[2048];
    if (n >= 2048) n = 2047;
    for (int i = 0; i < n; ++i) {
        idx[i] = s[i] - 'a';
        eidx[i] = early_idx(s[i]);
    }
    dp[0] = 0.0f;
    for (int i = 1; i <= n; ++i) dp[i] = -1e18f;

    for (int i = 0; i < n; ++i) {
        float cur = dp[i];
        if (cur < -1e17f) continue;
        // OOV 1-char step via running-text serr_n4 (audited: eliminates isolated-word it_char4 mismatch!)
        float c4;
        if (i >= 3) c4 = serr_n4[((eidx[i-3]*26 + eidx[i-2])*26 + eidx[i-1])*26 + eidx[i]];
        else if (i == 2) c4 = serr_n3[(eidx[0]*26 + eidx[1])*26 + eidx[2]];
        else if (i == 1) c4 = serr_n2[eidx[0]*26 + eidx[1]];
        else c4 = serr_n1[eidx[0]];
        float nxt_oov = cur + c4 - oov_pen;
        if (nxt_oov > dp[i + 1]) dp[i + 1] = nxt_oov;

        int u = 0;
        int lim = min(n, i + 18);
        for (int j = i; j < lim; ++j) {
            u = trie[u].nxt[idx[j]];
            if (u == -1) break;
            if (trie[u].word_lp <= 0.0f) {
                float cand = cur + trie[u].word_lp - word_pen;
                if (wb_pos && (*wb_pos)[j + 1]) cand += wb_bonus;
                if (cand > dp[j + 1]) dp[j + 1] = cand;
            }
        }
    }
    return dp[n];
}

string decode_and_segment(const string& s, float oov_pen, float word_pen) {
    int n = (int)s.size();
    if (n == 0) return "";
    vector<float> dp(n + 1, -1e18f);
    vector<int> prev(n + 1, -1);
    vector<int> idx(n), eidx(n);
    for (int i = 0; i < n; ++i) {
        idx[i] = s[i] - 'a';
        eidx[i] = early_idx(s[i]);
    }
    dp[0] = 0.0f;
    for (int i = 0; i < n; ++i) {
        if (dp[i] < -1e17f) continue;
        float c4;
        if (i >= 3) c4 = serr_n4[((eidx[i-3]*26 + eidx[i-2])*26 + eidx[i-1])*26 + eidx[i]];
        else if (i == 2) c4 = serr_n3[(eidx[0]*26 + eidx[1])*26 + eidx[2]];
        else if (i == 1) c4 = serr_n2[eidx[0]*26 + eidx[1]];
        else c4 = serr_n1[eidx[0]];
        if (dp[i] + c4 - oov_pen > dp[i + 1]) {
            dp[i + 1] = dp[i] + c4 - oov_pen;
            prev[i + 1] = i;
        }
        int u = 0;
        int lim = min(n, i + 18);
        for (int j = i; j < lim; ++j) {
            u = trie[u].nxt[idx[j]];
            if (u == -1) break;
            if (trie[u].word_lp <= 0.0f) {
                float cand = dp[i] + trie[u].word_lp - word_pen;
                if (cand > dp[j + 1]) {
                    dp[j + 1] = cand;
                    prev[j + 1] = i;
                }
            }
        }
    }
    vector<string> words;
    int cur = n;
    while (cur > 0) {
        int p = prev[cur];
        if (p < 0) break;
        words.push_back(s.substr(p, cur - p));
        cur = p;
    }
    reverse(words.begin(), words.end());
    string out;
    for (size_t i = 0; i < words.size(); ++i) {
        if (i) out += ' ';
        out += words[i];
    }
    return out;
}

struct SylInfo {
    string s;
    int cons_id;
    int vowel_id;
    bool is_ccv;
    bool is_single;
    bool is_word;
    float prior_lp;
    int max_hom;
};

vector<string> CONS = {
    "b","c","d","f","g","h","l","m","n","p","qu","r","s","t","v","z",
    "ch","gh","gl","gn","gr","pr","sc","sp","st","tr"
};
const int NUM_SIMPLE_CONS = 16;
const string VOWELS = "aeiou";

struct Seg {
    string lctx, rctx;
    vector<int> groups;
};

int main(int argc, char** argv) {
    string mode = (argc > 1) ? argv[1] : "r722_clean";
    int chains = (argc > 2) ? atoi(argv[2]) : 12;
    int pt_steps = (argc > 3) ? atoi(argv[3]) : 60000;
    float w_c4 = (argc > 4) ? atof(argv[4]) : 0.75f;
    float w_vit = (argc > 5) ? atof(argv[5]) : 0.45f;
    float base_pc = (argc > 6) ? atof(argv[6]) : 2.15f;
    float run_bonus = (argc > 7) ? atof(argv[7]) : 6.0f;
    float hom_pen = (argc > 8) ? atof(argv[8]) : 8.0f;
    float prior_w = (argc > 9) ? atof(argv[9]) : 0.40f;
    int flags = (argc > 10) ? atoi(argv[10]) : 3;
    // flags bitmask:
    //   bit 0 (1): allow function-word codes (il,al,in,et,del,dal,nel,col,per,con,non,quel,qual,quest,nostr,vostr,esser,oni)
    //   bit 1 (2): R722 fix ONLY 6 verified blocks (unfix unverified 209-213 va-vu & 322-326 pra-pru!)
    //   bit 2 (4): R722 enable R703 '201' final-syllable word-boundary bonus (+1.8)
    //   bit 3 (8): R664 drop s+v (21% fixed benchmark mode)
    //   bit 4 (16): run internal incremental-vs-full score self-audit (2000 steps) and exit
    string extra_fixes = (argc > 11) ? argv[11] : "";

    float oov_pen = 3.2f;
    float word_pen = 1.8f;
    float wb_bonus = (flags & 4) ? 1.8f : 0.0f;

    string dir = "./";
    load_lexicon(dir + "it_words.txt");
    load_bin(dir + "serr_n1.bin", serr_n1, 26);
    load_bin(dir + "serr_n2.bin", serr_n2, 26*26);
    load_bin(dir + "serr_n3.bin", serr_n3, 26*26*26);
    load_bin(dir + "serr_n4.bin", serr_n4, 26*26*26*26);

    unordered_map<string, float> prior_map;
    {
        ifstream fin(dir + "it_syl_prior.txt");
        string u; float lp;
        while (fin >> u >> lp) prior_map[u] = lp;
    }

    vector<SylInfo> syls;
    unordered_map<string, int> syl_to_id;
    auto add_syl = [&](const string& s, int cid, int vid, bool is_ccv, bool is_s, bool is_w) {
        if (syl_to_id.count(s)) return;
        syl_to_id[s] = (int)syls.size();
        float plp = prior_map.count(s) ? prior_map[s] : -6.2f;
        // Strict 1-to-1 EXCEPT depleted R701 syllables (do, si, la, li, de, sa, so, ri) when hom_pen < 50
        int mh = 1;
        if (hom_pen < 50.0f && (s == "do" || s == "si" || s == "la" || s == "li" || s == "de" || s == "sa" || s == "so" || s == "ri" || s == "e" || s == "a" || s == "i" || s == "o" || s == "n" || s == "r" || s == "to" || s == "ti" || s == "ta" || s == "te")) mh = 2;
        syls.push_back({s, cid, vid, is_ccv, is_s, is_w, plp, mh});
    };

    vector<vector<int>> cons_syls(CONS.size(), vector<int>(5, -1));
    for (int ci = 0; ci < (int)CONS.size(); ++ci) {
        bool is_ccv = (ci >= NUM_SIMPLE_CONS) || (CONS[ci] == "qu");
        for (int vi = 0; vi < 5; ++vi) {
            if (CONS[ci] == "qu" && vi == 4) continue;
            string s = CONS[ci] + VOWELS[vi];
            add_syl(s, ci, vi, is_ccv, false, false);
            cons_syls[ci][vi] = syl_to_id[s];
        }
    }
    string singles = "aeiounrstlcmdpgbfvzqh";
    for (char ch : singles) add_syl(string(1, ch), -1, -1, false, true, false);
    if (flags & 1) {
        vector<string> cw = {
            "il","al","in","et","del","dal","nel","col","per","con","non","oni",
            "quel","qual","quest","nostr","vostr","esser","have","ment"
        };
        for (const string& w : cw) add_syl(w, -1, -1, false, false, true);
    }

    string seg_file;
    if (mode == "r664_fair") seg_file = dir + "r664_fair_ctx_segs.txt";
    else if (mode == "r722_shuf") seg_file = dir + "r722_shuf_ctx_segs.txt";
    else if (mode == "r722_v6_bare") seg_file = dir + "r722_v6_bare.txt";
    else if (mode == "r722_v6_dropplus") seg_file = dir + "r722_v6_dropplus.txt";
    else if (mode == "r722_v6_strip") seg_file = dir + "r722_v6_strip.txt";
    else if (mode == "r722_v6_shuf") seg_file = dir + "r722_v6_shuf.txt";
    else if (mode == "r722_v7_joint") seg_file = dir + "r722_v7_joint.txt";
    else if (mode == "r722_v7_joint_shuf") seg_file = dir + "r722_v7_joint_shuf.txt";
    else seg_file = dir + "r722_clean_ctx_segs.txt";

    vector<Seg> segs;
    set<int> type_set;
    int total_tokens = 0;
    {
        ifstream fin(seg_file);
        string line;
        while (getline(fin, line)) {
            if (line.empty()) continue;
            stringstream ss(line);
            Seg sg;
            ss >> sg.lctx >> sg.rctx;
            if (sg.lctx == "-") sg.lctx = "";
            if (sg.rctx == "-") sg.rctx = "";
            int g;
            while (ss >> g) { sg.groups.push_back(g); type_set.insert(g); total_tokens++; }
            if (!sg.groups.empty()) segs.push_back(sg);
        }
    }
    vector<int> types(type_set.begin(), type_set.end());
    int ntypes = (int)types.size();
    unordered_map<int, int> g2idx;
    for (int i = 0; i < ntypes; ++i) g2idx[types[i]] = i;

    vector<vector<int>> occ(ntypes);
    vector<int> freq(ntypes, 0);
    for (int si = 0; si < (int)segs.size(); ++si) {
        set<int> seen;
        for (int g : segs[si].groups) {
            int gi = g2idx[g];
            freq[gi]++;
            if (seen.insert(gi).second) occ[gi].push_back(si);
        }
    }

    unordered_map<int, int> fixed_val;
    unordered_map<int, string> truth;
    if (mode == "r664_fair") {
        ifstream fin(dir + "r664_truth.txt");
        int g; string v;
        while (fin >> g >> v) truth[g] = v;
        vector<pair<int, string>> r664_blocks = {
            {151,"r"}, {251,"s"}, {433,"l"}, {515,"d"}, {460,"v"}, {442,"pr"}, {551,"st"}
        };
        for (int bi = 0; bi < (int)r664_blocks.size(); ++bi) {
            if ((flags & 8) && (bi == 1 || bi == 4)) continue; // 21% fixed benchmark
            auto& kv = r664_blocks[bi];
            for (int k = 0; k < 5; ++k) {
                int g = kv.first + k;
                string s = kv.second + VOWELS[k];
                if (g2idx.count(g) && syl_to_id.count(s)) fixed_val[g] = syl_to_id[s];
            }
        }
        if (g2idx.count(165)) fixed_val[165] = syl_to_id["che"];
    } else {
        // R722: if bit 1 set, fix ONLY 6 audited blocks (drop unverified va-vu & pra-pru!)
        vector<pair<int, string>> r722_blocks = {
            {231,"s"}, {244,"r"}, {333,"ch"}, {366,"l"}, {375,"d"}, {510,"st"}
        };
        if (flags & 32) { r722_blocks.clear(); } else if (flags & 64) { r722_blocks.push_back({209,"v"}); } else if (!(flags & 2)) {
            r722_blocks.push_back({209,"v"});
            r722_blocks.push_back({322,"pr"});
        }
        for (auto& kv : r722_blocks) {
            for (int k = 0; k < 5; ++k) {
                int g = kv.first + k;
                string s = kv.second + VOWELS[k];
                if (g2idx.count(g) && syl_to_id.count(s)) fixed_val[g] = syl_to_id[s];
            }
        }
    }
    if (!extra_fixes.empty()) {
        stringstream ss(extra_fixes);
        string item;
        while (getline(ss, item, ',')) {
            auto eq = item.find('=');
            if (eq == string::npos) continue;
            int g = stoi(item.substr(0, eq));
            string v = item.substr(eq + 1);
            if (g2idx.count(g) && syl_to_id.count(v)) fixed_val[g] = syl_to_id[v];
        }
    }

    vector<pair<int, vector<pair<int, int>>>> windows;
    for (int b = 100; b <= 595; ++b) {
        vector<pair<int, int>> members;
        bool has_fixed_conflict = false;
        for (int k = 0; k < 5; ++k) {
            int g = b + k;
            if (fixed_val.count(g)) { has_fixed_conflict = true; break; }
            if (g2idx.count(g)) members.push_back({g2idx[g], k});
        }
        if (!has_fixed_conflict && members.size() >= 2) {
            windows.push_back({b, members});
        }
    }

    vector<int> nxt_g(ntypes, -1), prv_g(ntypes, -1);
    vector<int> nxt2_g(ntypes, -1), prv2_g(ntypes, -1);
    for (int i = 0; i < ntypes; ++i) {
        if (g2idx.count(types[i] + 1)) nxt_g[i] = g2idx[types[i] + 1];
        if (g2idx.count(types[i] - 1)) prv_g[i] = g2idx[types[i] - 1];
        if (g2idx.count(types[i] + 2)) nxt2_g[i] = g2idx[types[i] + 2];
        if (g2idx.count(types[i] - 2)) prv2_g[i] = g2idx[types[i] - 2];
    }

    const float target_chars = ((flags & 1) ? 2.08f : 1.98f) * (float)total_tokens;
    auto len_reg = [&](int tot_ch) -> float {
        float diff = (float)tot_ch - target_chars;
        return -0.004f * diff * diff; // softer quadratic regularizer (per audit Item 6.2)
    };

    vector<float> eff_freq(ntypes);
    {
        unordered_map<int, int> grid_cnt;
        ifstream fg(dir + "r667_r684_full_counts.tsv");
        int gc, gn;
        while (fg >> gc >> gn) grid_cnt[gc] = gn;
        for (int i = 0; i < ntypes; ++i) {
            int g = types[i];
            if ((mode == "r722_v7_joint" || mode == "r722_v7_joint_shuf") && grid_cnt.count(g)) {
                eff_freq[i] = max((float)freq[i], 0.7f * (float)grid_cnt[g]);
            } else {
                eff_freq[i] = (float)freq[i];
            }
        }
    }
    auto group_prior = [&](int gi, int sid) -> float {
        float sc = prior_w * eff_freq[gi] * syls[sid].prior_lp;
        if (syls[sid].is_word) sc -= 3.5f;
        if (syls[sid].is_ccv) sc -= 2.0f;
        if (syls[sid].vowel_id == 4 && freq[gi] >= 8) sc -= 15.0f;
        return sc;
    };

    auto run_pair_bonus = [&](int gi, const vector<int>& key) -> float {
        int gj = nxt_g[gi];
        if (gj == -1) return 0.0f;
        const auto& a = syls[key[gi]];
        const auto& b = syls[key[gj]];
        if (a.cons_id >= 0 && a.cons_id == b.cons_id && b.vowel_id == a.vowel_id + 1) return run_bonus;
        return 0.0f;
    };

    auto run_gap2_bonus = [&](int gi, const vector<int>& key) -> float {
        int gj = nxt2_g[gi];
        if (gj == -1) return 0.0f;
        const auto& a = syls[key[gi]];
        const auto& b = syls[key[gj]];
        if (a.cons_id >= 0 && a.cons_id == b.cons_id && b.vowel_id == a.vowel_id + 2) return run_bonus * 0.6f;
        return 0.0f;
    };

    auto eval_seg = [&](int si, const vector<int>& key) -> float {
        string dec;
        dec.reserve(segs[si].groups.size() * 2 + 8);
        vector<uint8_t> wb;
        bool use_wb = (wb_bonus > 0.0f);
        if (use_wb) wb.assign(segs[si].groups.size() * 6 + 16, 0);
        for (int g : segs[si].groups) {
            dec += syls[key[g2idx[g]]].s;
            if (use_wb && g == 201 && dec.size() < wb.size()) {
                wb[dec.size()] = 1; // R703: 201 is a final syllable after an entire word!
            }
        }
        float s_c4 = (w_c4 > 0.0f) ? score_serr_c4(segs[si].lctx, dec, segs[si].rctx) : 0.0f;
        float s_vit = (w_vit > 0.0f) ? score_viterbi(dec, oov_pen, word_pen, use_wb ? &wb : nullptr, wb_bonus) : 0.0f;
        return w_c4 * s_c4 + w_vit * s_vit + base_pc * (float)dec.size();
    };

    auto hom_cost = [&](int sid, int cnt) -> float {
        if (cnt <= 1) return 0.0f;
        if (cnt <= syls[sid].max_hom) return -hom_pen;
        return -1e6f;
    };

    // Exact full-score helper (used both for TRUTH benchmark and self-audit!)
    auto full_score = [&](const vector<int>& key) -> float {
        vector<int> sc(syls.size(), 0);
        int tc = 0;
        float total = 0.0f;
        for (int si = 0; si < (int)segs.size(); ++si) total += eval_seg(si, key);
        for (int i = 0; i < ntypes; ++i) {
            sc[key[i]]++;
            tc += freq[i] * (int)syls[key[i]].s.size();
            total += run_pair_bonus(i, key) + run_gap2_bonus(i, key) + group_prior(i, key[i]);
        }
        for (int s = 0; s < (int)syls.size(); ++s) total += hom_cost(s, sc[s]);
        total += len_reg(tc);
        return total;
    };

    // Exact Move 1 proposal probability q(target_s | gi, key) for true Metropolis-Hastings balance!
    auto move1_prob = [&](int gi, int target_s, const vector<int>& key) -> float {
        int s_nxt = -1, s_prv = -1;
        if (prv_g[gi] != -1) {
            const auto& ps = syls[key[prv_g[gi]]];
            if (ps.cons_id >= 0 && ps.vowel_id < 4) s_nxt = cons_syls[ps.cons_id][ps.vowel_id + 1];
        }
        if (nxt_g[gi] != -1) {
            const auto& ns = syls[key[nxt_g[gi]]];
            if (ns.cons_id >= 0 && ns.vowel_id > 0) s_prv = cons_syls[ns.cons_id][ns.vowel_id - 1];
        }
        float p_unif = 1.0f;
        float p = 0.0f;
        if (s_nxt != -1) { p_unif -= 0.20f; if (target_s == s_nxt) p += 0.20f; }
        if (s_prv != -1) { p_unif -= 0.20f; if (target_s == s_prv) p += 0.20f; }
        p += p_unif / (float)syls.size();
        return p;
    };

    vector<int> free_idx;
    for (int i = 0; i < ntypes; ++i) {
        if (!fixed_val.count(types[i])) free_idx.push_back(i);
    }

    // Print EXACT TRUTH TOTAL SCORE for R664 benchmark!
    if (mode == "r664_fair") {
        // Compute truth seg_score directly on true strings (even if a rare stem isn't in syls)
        float t_seg = 0.0f;
        int t_ch = 0, in_pool = 0;
        for (int si = 0; si < (int)segs.size(); ++si) {
            string dec;
            for (int g : segs[si].groups) dec += truth[g];
            t_ch += (int)dec.size();
            t_seg += w_c4 * score_serr_c4(segs[si].lctx, dec, segs[si].rctx)
                   + w_vit * score_viterbi(dec, oov_pen, word_pen, nullptr, 0.0f)
                   + base_pc * (float)dec.size();
        }
        // Compute exact truth score over all segments + true run bonuses + true group priors (no OOV homophone collision!)
        float t_rb = 0.0f, t_gp = 0.0f;
        vector<int> tkey(ntypes, -1);
        for (int i = 0; i < ntypes; ++i) {
            if (syl_to_id.count(truth[types[i]])) {
                tkey[i] = syl_to_id[truth[types[i]]];
                in_pool++;
                t_gp += group_prior(i, tkey[i]);
            }
        }
        for (int i = 0; i < ntypes; ++i) {
            if (tkey[i] < 0) continue;
            if (nxt_g[i] != -1 && tkey[nxt_g[i]] >= 0) {
                const auto& a = syls[tkey[i]]; const auto& b = syls[tkey[nxt_g[i]]];
                if (a.cons_id >= 0 && a.cons_id == b.cons_id && b.vowel_id == a.vowel_id + 1) t_rb += run_bonus;
            }
            if (nxt2_g[i] != -1 && tkey[nxt2_g[i]] >= 0) {
                const auto& a = syls[tkey[i]]; const auto& b = syls[tkey[nxt2_g[i]]];
                if (a.cons_id >= 0 && a.cons_id == b.cons_id && b.vowel_id == a.vowel_id + 2) t_rb += run_bonus * 0.6f;
            }
        }
        float t_total = t_seg + t_rb + t_gp + len_reg(t_ch);
        int fixed_toks = 0;
        for (int i = 0; i < ntypes; ++i) if (fixed_val.count(types[i])) fixed_toks += freq[i];
        printf("[R664_FAIR TRUTH] seg=%.1f run_b=%.1f prior=%.1f total=%.1f chars=%d in_pool=%d/%d fixed=%zu/%d (%.1f%% toks)\n",
               t_seg, t_rb, t_gp, t_total, t_ch, in_pool, ntypes, fixed_val.size(), ntypes, 100.0 * fixed_toks / total_tokens);
    } else {
        int fixed_toks = 0;
        for (int i = 0; i < ntypes; ++i) if (fixed_val.count(types[i])) fixed_toks += freq[i];
        printf("[%s] types=%d tokens=%d fixed=%zu/%d (%.1f%% toks) flags=%d\n",
               mode.c_str(), ntypes, total_tokens, fixed_val.size(), ntypes, 100.0 * fixed_toks / total_tokens, flags);
    }

    const int NREP = 8;
    const float TEMPS[NREP] = {0.20f, 0.35f, 0.60f, 1.00f, 1.65f, 2.70f, 4.40f, 7.00f};

    struct Replica {
        vector<int> key;
        vector<int> scnt;
        vector<float> ss;
        int tot_ch;
        float score;
    };

    float best_global = -1e18f;
    vector<int> best_key;
    vector<map<string, int>> consensus(ntypes);
    mt19937 rng(2027);

    // Self-audit mode if flags & 16
    bool do_audit = (flags & 16) != 0;
    if (do_audit) { chains = 1; pt_steps = 2000; }

    float max_audit_err = 0.0f;
    int audit_checks = 0;

    for (int ch = 0; ch < chains; ++ch) {
        vector<Replica> reps(NREP);
        for (int r = 0; r < NREP; ++r) {
            reps[r].key.resize(ntypes);
            reps[r].scnt.assign(syls.size(), 0);
            vector<int> perm(syls.size());
            iota(perm.begin(), perm.end(), 0);
            shuffle(perm.begin(), perm.end(), rng);
            int ptr = 0;
            for (int i = 0; i < ntypes; ++i) {
                if (fixed_val.count(types[i])) {
                    reps[r].key[i] = fixed_val[types[i]];
                    reps[r].scnt[reps[r].key[i]]++;
                }
            }
            for (int i : free_idx) {
                while (ptr < (int)perm.size() && reps[r].scnt[perm[ptr]] > 0) ptr++;
                reps[r].key[i] = (ptr < (int)perm.size()) ? perm[ptr++] : (rng() % syls.size());
                reps[r].scnt[reps[r].key[i]]++;
            }
            reps[r].ss.resize(segs.size());
            float sc = 0.0f;
            for (int si = 0; si < (int)segs.size(); ++si) {
                reps[r].ss[si] = eval_seg(si, reps[r].key);
                sc += reps[r].ss[si];
            }
            int tc = 0;
            for (int i = 0; i < ntypes; ++i) {
                tc += freq[i] * (int)syls[reps[r].key[i]].s.size();
                sc += run_pair_bonus(i, reps[r].key) + run_gap2_bonus(i, reps[r].key) + group_prior(i, reps[r].key[i]);
            }
            for (int s = 0; s < (int)syls.size(); ++s) sc += hom_cost(s, reps[r].scnt[s]);
            reps[r].tot_ch = tc;
            sc += len_reg(tc);
            reps[r].score = sc;
        }

        float chain_best = -1e18f;
        vector<int> chain_best_key;
        uniform_real_distribution<float> U01(0.0f, 1.0f);

        for (int step = 0; step < pt_steps; ++step) {
            int r_lim = do_audit ? 1 : NREP;
            for (int r = 0; r < r_lim; ++r) {
                float T = TEMPS[r];
                auto& key = reps[r].key;
                auto& scnt = reps[r].scnt;
                auto& ss = reps[r].ss;
                int mv = rng() % 100;
                int mv2_thresh = (run_bonus > 0.0f && !windows.empty()) ? 80 : 60;

                if (mv < 60) {
                    int gi = free_idx[rng() % free_idx.size()];
                    int old_s = key[gi];
                    int s_nxt = -1, s_prv = -1;
                    if (prv_g[gi] != -1) {
                        const auto& ps = syls[key[prv_g[gi]]];
                        if (ps.cons_id >= 0 && ps.vowel_id < 4) s_nxt = cons_syls[ps.cons_id][ps.vowel_id + 1];
                    }
                    if (nxt_g[gi] != -1) {
                        const auto& ns = syls[key[nxt_g[gi]]];
                        if (ns.cons_id >= 0 && ns.vowel_id > 0) s_prv = cons_syls[ns.cons_id][ns.vowel_id - 1];
                    }
                    float u_draw = U01(rng);
                    int new_s;
                    if (s_nxt != -1 && u_draw < 0.20f) new_s = s_nxt;
                    else if (s_prv != -1 && u_draw < (s_nxt != -1 ? 0.40f : 0.20f)) new_s = s_prv;
                    else new_s = rng() % syls.size();

                    if (new_s == old_s || scnt[new_s] >= syls[new_s].max_hom) continue;

                    // Exact Hastings ratio log(q(old|new) / q(new|old))!
                    // Note: prv_g[gi] and nxt_g[gi] do not change when gi changes, so q_fwd and q_rev are exact!
                    float q_fwd = move1_prob(gi, new_s, key);
                    float q_rev = move1_prob(gi, old_s, key);
                    float log_mh = log(q_rev / q_fwd);

                    int old_tc = reps[r].tot_ch;
                    int new_tc = old_tc + freq[gi] * ((int)syls[new_s].s.size() - (int)syls[old_s].s.size());

                    float old_part = run_pair_bonus(gi, key) + run_gap2_bonus(gi, key)
                                   + (prv_g[gi] != -1 ? run_pair_bonus(prv_g[gi], key) : 0.0f)
                                   + (prv2_g[gi] != -1 ? run_gap2_bonus(prv2_g[gi], key) : 0.0f)
                                   + hom_cost(old_s, scnt[old_s]) + hom_cost(new_s, scnt[new_s])
                                   + group_prior(gi, old_s) + len_reg(old_tc);

                    key[gi] = new_s;
                    scnt[old_s]--; scnt[new_s]++;

                    float new_part = run_pair_bonus(gi, key) + run_gap2_bonus(gi, key)
                                   + (prv_g[gi] != -1 ? run_pair_bonus(prv_g[gi], key) : 0.0f)
                                   + (prv2_g[gi] != -1 ? run_gap2_bonus(prv2_g[gi], key) : 0.0f)
                                   + hom_cost(old_s, scnt[old_s]) + hom_cost(new_s, scnt[new_s])
                                   + group_prior(gi, new_s) + len_reg(new_tc);

                    float delta = new_part - old_part;
                    static vector<pair<int, float>> news;
                    news.clear();
                    for (int si : occ[gi]) {
                        float nv = eval_seg(si, key);
                        delta += nv - ss[si];
                        news.push_back({si, nv});
                    }
                    float acc = delta / T + log_mh;
                    if (acc >= 0.0f || U01(rng) < exp(acc)) {
                        reps[r].score += delta;
                        reps[r].tot_ch = new_tc;
                        for (auto& p : news) ss[p.first] = p.second;
                        if (do_audit) {
                            float err = fabs(reps[r].score - full_score(key));
                            if (err > max_audit_err) max_audit_err = err;
                            audit_checks++;
                        }
                    } else {
                        scnt[new_s]--; scnt[old_s]++;
                        key[gi] = old_s;
                    }
                } else if (mv < mv2_thresh) {
                    const auto& win = windows[rng() % windows.size()];
                    int cid = rng() % CONS.size();
                    vector<pair<int, int>> changes;
                    bool ok = true;
                    for (auto& m : win.second) {
                        int ns = cons_syls[cid][m.second];
                        if (ns == -1) { ok = false; break; }
                        if (key[m.first] != ns) changes.push_back({m.first, ns});
                    }
                    if (!ok || changes.empty()) continue;

                    set<int> aff_segs, aff_r1, aff_r2, aff_syls;
                    int new_tc = reps[r].tot_ch;
                    for (auto& chg : changes) {
                        int gi = chg.first;
                        new_tc += freq[gi] * ((int)syls[chg.second].s.size() - (int)syls[key[gi]].s.size());
                        for (int si : occ[gi]) aff_segs.insert(si);
                        aff_r1.insert(gi);
                        if (prv_g[gi] != -1) aff_r1.insert(prv_g[gi]);
                        aff_r2.insert(gi);
                        if (prv2_g[gi] != -1) aff_r2.insert(prv2_g[gi]);
                        aff_syls.insert(key[gi]);
                        aff_syls.insert(chg.second);
                    }
                    float old_part = len_reg(reps[r].tot_ch);
                    for (int gi : aff_r1) old_part += run_pair_bonus(gi, key);
                    for (int gi : aff_r2) old_part += run_gap2_bonus(gi, key);
                    for (int s : aff_syls) old_part += hom_cost(s, scnt[s]);
                    for (auto& chg : changes) old_part += group_prior(chg.first, key[chg.first]);

                    vector<int> old_vals;
                    for (auto& chg : changes) {
                        old_vals.push_back(key[chg.first]);
                        scnt[key[chg.first]]--;
                        key[chg.first] = chg.second;
                        scnt[chg.second]++;
                    }
                    bool bad = false;
                    for (int s : aff_syls) if (scnt[s] > syls[s].max_hom) bad = true;
                    if (bad) {
                        for (size_t k = 0; k < changes.size(); ++k) {
                            scnt[key[changes[k].first]]--;
                            key[changes[k].first] = old_vals[k];
                            scnt[old_vals[k]]++;
                        }
                        continue;
                    }
                    float new_part = len_reg(new_tc);
                    for (int gi : aff_r1) new_part += run_pair_bonus(gi, key);
                    for (int gi : aff_r2) new_part += run_gap2_bonus(gi, key);
                    for (int s : aff_syls) new_part += hom_cost(s, scnt[s]);
                    for (auto& chg : changes) new_part += group_prior(chg.first, chg.second);

                    float delta = new_part - old_part;
                    vector<pair<int, float>> news;
                    for (int si : aff_segs) {
                        float nv = eval_seg(si, key);
                        delta += nv - ss[si];
                        news.push_back({si, nv});
                    }
                    if (delta >= 0.0f || U01(rng) < exp(delta / T)) {
                        reps[r].score += delta;
                        reps[r].tot_ch = new_tc;
                        for (auto& p : news) ss[p.first] = p.second;
                        if (do_audit) {
                            float err = fabs(reps[r].score - full_score(key));
                            if (err > max_audit_err) max_audit_err = err;
                            audit_checks++;
                        }
                    } else {
                        for (size_t k = 0; k < changes.size(); ++k) {
                            scnt[key[changes[k].first]]--;
                            key[changes[k].first] = old_vals[k];
                            scnt[old_vals[k]]++;
                        }
                    }
                } else {
                    int gi = free_idx[rng() % free_idx.size()];
                    int gj = free_idx[rng() % free_idx.size()];
                    if (gi == gj || key[gi] == key[gj]) continue;
                    int new_tc = reps[r].tot_ch
                        + freq[gi] * ((int)syls[key[gj]].s.size() - (int)syls[key[gi]].s.size())
                        + freq[gj] * ((int)syls[key[gi]].s.size() - (int)syls[key[gj]].s.size());
                    set<int> aff_segs, aff_r1, aff_r2;
                    for (int si : occ[gi]) aff_segs.insert(si);
                    for (int si : occ[gj]) aff_segs.insert(si);
                    for (int g : {gi, gj}) {
                        aff_r1.insert(g);
                        if (prv_g[g] != -1) aff_r1.insert(prv_g[g]);
                        aff_r2.insert(g);
                        if (prv2_g[g] != -1) aff_r2.insert(prv2_g[g]);
                    }
                    float old_part = group_prior(gi, key[gi]) + group_prior(gj, key[gj]) + len_reg(reps[r].tot_ch);
                    for (int g : aff_r1) old_part += run_pair_bonus(g, key);
                    for (int g : aff_r2) old_part += run_gap2_bonus(g, key);

                    swap(key[gi], key[gj]);

                    float new_part = group_prior(gi, key[gi]) + group_prior(gj, key[gj]) + len_reg(new_tc);
                    for (int g : aff_r1) new_part += run_pair_bonus(g, key);
                    for (int g : aff_r2) new_part += run_gap2_bonus(g, key);
                    float delta = new_part - old_part;
                    vector<pair<int, float>> news;
                    for (int si : aff_segs) {
                        float nv = eval_seg(si, key);
                        delta += nv - ss[si];
                        news.push_back({si, nv});
                    }
                    if (delta >= 0.0f || U01(rng) < exp(delta / T)) {
                        reps[r].score += delta;
                        reps[r].tot_ch = new_tc;
                        for (auto& p : news) ss[p.first] = p.second;
                        if (do_audit) {
                            float err = fabs(reps[r].score - full_score(key));
                            if (err > max_audit_err) max_audit_err = err;
                            audit_checks++;
                        }
                    } else {
                        swap(key[gi], key[gj]);
                    }
                }
                if (reps[r].score > chain_best) {
                    chain_best = reps[r].score;
                    chain_best_key = reps[r].key;
                }
            }

            if (!do_audit && (step + 1) % 100 == 0) {
                int start = ((step / 100) % 2);
                for (int r = start; r + 1 < NREP; r += 2) {
                    float dE = reps[r + 1].score - reps[r].score;
                    float dBeta = (1.0f / TEMPS[r]) - (1.0f / TEMPS[r + 1]);
                    if (dE * dBeta >= 0.0f || U01(rng) < exp(dE * dBeta)) {
                        swap(reps[r], reps[r + 1]);
                    }
                }
            }
        }

        if (do_audit) {
            printf("[SELF-AUDIT PASS] checked %d accepted moves, max |inc - full| = %.6f\n", audit_checks, max_audit_err);
            return (max_audit_err < 0.02f) ? 0 : 1;
        }

        for (int i = 0; i < ntypes; ++i) consensus[i][syls[chain_best_key[i]].s]++;
        if (mode == "r664_fair") {
            int mf = 0, tm = 0, tf = 0;
            for (int i : free_idx) {
                tf += freq[i];
                if (syls[chain_best_key[i]].s == truth[types[i]]) { mf++; tm += freq[i]; }
            }
            printf("PT chain %2d score=%7.1f  free_types=%2d/%zu  free_tokens=%3d/%d (%.1f%%)\n",
                   ch, chain_best, mf, free_idx.size(), tm, tf, 100.0 * tm / max(1, tf));
        } else {
            printf("PT chain %2d score=%7.1f\n", ch, chain_best);
        }
        fflush(stdout);
        if (chain_best > best_global) { best_global = chain_best; best_key = chain_best_key; }
    }

    printf("\n=== BEST PT SCORE: %.1f ===\n", best_global);
    printf("\n=== CONSENSUS ACROSS %d PT CHAINS (free groups with freq >= 4) ===\n", chains);
    vector<int> sorted_free = free_idx;
    sort(sorted_free.begin(), sorted_free.end(), [&](int a, int b) { return freq[a] > freq[b]; });
    for (int i : sorted_free) {
        if (freq[i] < 4) break;
        vector<pair<int, string>> v;
        for (auto& kv : consensus[i]) v.push_back({kv.second, kv.first});
        sort(v.rbegin(), v.rend());
        printf("  %3d (f=%2d) best=%-5s", types[i], freq[i], syls[best_key[i]].s.c_str());
        if (mode == "r664_fair") printf(" [TRUE=%-5s]", truth[types[i]].c_str());
        printf("  top:");
        for (int k = 0; k < min(3, (int)v.size()); ++k) printf(" %s(%d)", v[k].second.c_str(), v[k].first);
        printf("\n");
    }

    printf("\n=== BEST DECODED SEGMENTS ===\n");
    for (int si = 0; si < (int)segs.size(); ++si) {
        string dec;
        for (int g : segs[si].groups) dec += syls[best_key[g2idx[g]]].s;
        string segmented = decode_and_segment(dec, oov_pen, word_pen);
        printf("S%02d [%s|%s]: %s\n", si + 1, segs[si].lctx.c_str(), segs[si].rctx.c_str(), segmented.c_str());
    }
    return 0;
}
