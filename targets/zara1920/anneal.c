/* Fast incremental 4-gram homophonic substitution simulated annealing solver in C.
 * Reads binary 4-gram float32 table [30*30*30*30], unigram ref probs [30],
 * and segmented integer symbol sequence; outputs best mapping across R restarts.
 */
#include <stdio.h>
#include <stdlib.h>
#include <stdint.h>
#include <string.h>
#include <math.h>

#define V 30
#define MAX_LEN 2048
#define MAX_SYM 256

static float lm4[V * V * V * V];
static float p_ref[V];
static int seq[MAX_LEN];       /* -1 = segment break */
static int seq_len = 0;
static int n_sym = 0;
static int sym_freq[MAX_SYM];
static int sym_pos_off[MAX_SYM + 1];
static int sym_pos[MAX_LEN * 2];
static int sym_fg_off[MAX_SYM + 1];
static int sym_fg[MAX_LEN * 8]; /* unique 4-gram start indices affected by symbol s */
static int n_valid_fg = 0;
static int fg_starts[MAX_LEN];

static inline uint64_t xorshift64(uint64_t *s) {
    uint64_t x = *s;
    x ^= x << 13;
    x ^= x >> 7;
    x ^= x << 17;
    return *s = x;
}

static inline double urand(uint64_t *s) {
    return (xorshift64(s) >> 11) * (1.0 / 9007199254740992.0);
}

static inline float score_fg_at(int i, const int *mp) {
    int a = mp[seq[i]];
    int b = mp[seq[i + 1]];
    int c = mp[seq[i + 2]];
    int d = mp[seq[i + 3]];
    return lm4[((a * V + b) * V + c) * V + d];
}

static double full_score(const int *mp, int total_toks, double kl_w, int max_hom, double hom_pen) {
    double ll = 0.0;
    for (int k = 0; k < n_valid_fg; k++) {
        ll += score_fg_at(fg_starts[k], mp);
    }
    int obs[V] = {0};
    int hc[V] = {0};
    for (int s = 0; s < n_sym; s++) {
        obs[mp[s]] += sym_freq[s];
        hc[mp[s]]++;
    }
    double kl = 0.0, pen = 0.0;
    double denom = total_toks + 0.2 * V;
    for (int c = 0; c < V; c++) {
        double pc = (obs[c] + 0.2) / denom;
        kl += p_ref[c] * log(p_ref[c] / pc) + pc * log(pc / p_ref[c]);
        if (hc[c] > max_hom) pen += hom_pen * (hc[c] - max_hom);
    }
    return ll - kl_w * kl - pen;
}

static double kl_pen_only(const int *obs, const int *hc, int total_toks, double kl_w, int max_hom, double hom_pen) {
    double kl = 0.0, pen = 0.0;
    double denom = total_toks + 0.2 * V;
    for (int c = 0; c < V; c++) {
        double pc = (obs[c] + 0.2) / denom;
        kl += p_ref[c] * log(p_ref[c] / pc) + pc * log(pc / p_ref[c]);
        if (hc[c] > max_hom) pen += hom_pen * (hc[c] - max_hom);
    }
    return kl_w * kl + pen;
}

int main(int argc, char **argv) {
    if (argc != 9) {
        fprintf(stderr, "Usage: %s lm4.bin ref.bin seq.txt restarts steps kl_w max_hom seed\n", argv[0]);
        return 1;
    }
    FILE *f1 = fopen(argv[1], "rb");
    if (!f1 || fread(lm4, sizeof(float), V*V*V*V, f1) != V*V*V*V) { fprintf(stderr, "Bad lm4\n"); return 1; }
    fclose(f1);

    FILE *f2 = fopen(argv[2], "rb");
    if (!f2 || fread(p_ref, sizeof(float), V, f2) != V) { fprintf(stderr, "Bad ref\n"); return 1; }
    fclose(f2);

    FILE *f3 = fopen(argv[3], "r");
    if (!f3) { fprintf(stderr, "Bad seq\n"); return 1; }
    if (fscanf(f3, "%d %d", &n_sym, &seq_len) != 2) return 1;
    if (n_sym < 1 || n_sym >= MAX_SYM || seq_len < 4 || seq_len > MAX_LEN) return 1;
    int total_toks = 0;
    memset(sym_freq, 0, sizeof(sym_freq));
    for (int i = 0; i < seq_len; i++) {
        if (fscanf(f3, "%d", &seq[i]) != 1) return 1;
        if (seq[i] >= n_sym || seq[i] < -1) return 1;
        if (seq[i] >= 0) {
            sym_freq[seq[i]]++;
            total_toks++;
        }
    }
    fclose(f3);

    int restarts = atoi(argv[4]);
    int steps = atoi(argv[5]);
    double kl_w = atof(argv[6]);
    int max_hom = atoi(argv[7]);
    uint64_t seed = strtoull(argv[8], NULL, 10);
    double hom_pen = 40.0;

    /* Precompute valid 4-gram starts and per-symbol affected 4-grams */
    n_valid_fg = 0;
    for (int i = 0; i <= seq_len - 4; i++) {
        if (seq[i] >= 0 && seq[i+1] >= 0 && seq[i+2] >= 0 && seq[i+3] >= 0) {
            fg_starts[n_valid_fg++] = i;
        }
    }
    int fg_cur = 0;
    for (int s = 0; s < n_sym; s++) {
        sym_fg_off[s] = fg_cur;
        for (int k = 0; k < n_valid_fg; k++) {
            int i = fg_starts[k];
            if (seq[i] == s || seq[i+1] == s || seq[i+2] == s || seq[i+3] == s) {
                sym_fg[fg_cur++] = i;
            }
        }
    }
    sym_fg_off[n_sym] = fg_cur;

    if (n_valid_fg == 0 || restarts < 1 || steps < 1) return 1;
    /* This run uses no constraints tying assignments together. */
    int n_grp = n_sym;
    int grp_members[MAX_SYM][1], grp_sz[MAX_SYM];
    for (int s = 0; s < n_sym; s++) {
        grp_members[s][0] = s;
        grp_sz[s] = 1;
    }

    int best_mp[MAX_SYM];
    double best_global = -1e18;
    double best_ll_global = -1e18;

    for (int r = 0; r < restarts; r++) {
        int mp[MAX_SYM];
        int obs[V] = {0};
        int hc[V] = {0};
        for (int g = 0; g < n_grp; g++) {
            int c = (int)(xorshift64(&seed) % V);
            for (int m = 0; m < grp_sz[g]; m++) {
                int s = grp_members[g][m];
                mp[s] = c;
                obs[c] += sym_freq[s];
                hc[c]++;
            }
        }
        double cur_ll = 0.0;
        for (int k = 0; k < n_valid_fg; k++) cur_ll += score_fg_at(fg_starts[k], mp);
        double cur_pen = kl_pen_only(obs, hc, total_toks, kl_w, max_hom, hom_pen);
        double cur_sc = cur_ll - cur_pen;

        int br_mp[MAX_SYM];
        memcpy(br_mp, mp, sizeof(int) * n_sym);
        double br_sc = cur_sc, br_ll = cur_ll;

        double T0 = 6.0, T1 = 0.08;
        double ratio = log(T1 / T0);
        for (int st = 0; st < steps; st++) {
            double T = T0 * exp(ratio * ((double)st / steps));
            double mv = urand(&seed);
            if (mv < 0.72) {
                /* Reassign one group g to new letter nc */
                int g = (int)(xorshift64(&seed) % n_grp);
                int oldc = mp[grp_members[g][0]];
                int nc = (int)(xorshift64(&seed) % V);
                if (nc == oldc) continue;
                /* Compute delta LL over affected 4-grams (dedup via small mark if group size > 1) */
                double old_sub = 0.0, new_sub = 0.0;
                if (grp_sz[g] == 1) {
                    int s = grp_members[g][0];
                    for (int p = sym_fg_off[s]; p < sym_fg_off[s+1]; p++) old_sub += score_fg_at(sym_fg[p], mp);
                    mp[s] = nc;
                    for (int p = sym_fg_off[s]; p < sym_fg_off[s+1]; p++) new_sub += score_fg_at(sym_fg[p], mp);
                    obs[oldc] -= sym_freq[s]; hc[oldc]--;
                    obs[nc]   += sym_freq[s]; hc[nc]++;
                } else {
                    static int seen_fg[MAX_LEN];
                    static int stamp = 0;
                    stamp++;
                    for (int m = 0; m < grp_sz[g]; m++) {
                        int s = grp_members[g][m];
                        for (int p = sym_fg_off[s]; p < sym_fg_off[s+1]; p++) {
                            int fi = sym_fg[p];
                            if (seen_fg[fi] != stamp) { seen_fg[fi] = stamp; old_sub += score_fg_at(fi, mp); }
                        }
                    }
                    for (int m = 0; m < grp_sz[g]; m++) {
                        int s = grp_members[g][m];
                        mp[s] = nc;
                        obs[oldc] -= sym_freq[s]; hc[oldc]--;
                        obs[nc]   += sym_freq[s]; hc[nc]++;
                    }
                    stamp++;
                    for (int m = 0; m < grp_sz[g]; m++) {
                        int s = grp_members[g][m];
                        for (int p = sym_fg_off[s]; p < sym_fg_off[s+1]; p++) {
                            int fi = sym_fg[p];
                            if (seen_fg[fi] != stamp) { seen_fg[fi] = stamp; new_sub += score_fg_at(fi, mp); }
                        }
                    }
                }
                double n_ll = cur_ll + (new_sub - old_sub);
                double n_pen = kl_pen_only(obs, hc, total_toks, kl_w, max_hom, hom_pen);
                double n_sc = n_ll - n_pen;
                if (n_sc >= cur_sc || urand(&seed) < exp((n_sc - cur_sc) / T)) {
                    cur_ll = n_ll; cur_pen = n_pen; cur_sc = n_sc;
                    if (cur_sc > br_sc) { br_sc = cur_sc; br_ll = cur_ll; memcpy(br_mp, mp, sizeof(int)*n_sym); }
                } else {
                    for (int m = 0; m < grp_sz[g]; m++) {
                        int s = grp_members[g][m];
                        mp[s] = oldc;
                        obs[nc]   -= sym_freq[s]; hc[nc]--;
                        obs[oldc] += sym_freq[s]; hc[oldc]++;
                    }
                }
            } else {
                /* Swap two groups g1, g2 */
                int g1 = (int)(xorshift64(&seed) % n_grp);
                int g2 = (int)(xorshift64(&seed) % n_grp);
                if (g1 == g2) continue;
                int c1 = mp[grp_members[g1][0]], c2 = mp[grp_members[g2][0]];
                if (c1 == c2) continue;
                static int seen_fg2[MAX_LEN];
                static int stamp2 = 0;
                double old_sub = 0.0, new_sub = 0.0;
                stamp2++;
                for (int m = 0; m < grp_sz[g1]; m++) {
                    int s = grp_members[g1][m];
                    for (int p = sym_fg_off[s]; p < sym_fg_off[s+1]; p++) {
                        int fi = sym_fg[p];
                        if (seen_fg2[fi] != stamp2) { seen_fg2[fi] = stamp2; old_sub += score_fg_at(fi, mp); }
                    }
                }
                for (int m = 0; m < grp_sz[g2]; m++) {
                    int s = grp_members[g2][m];
                    for (int p = sym_fg_off[s]; p < sym_fg_off[s+1]; p++) {
                        int fi = sym_fg[p];
                        if (seen_fg2[fi] != stamp2) { seen_fg2[fi] = stamp2; old_sub += score_fg_at(fi, mp); }
                    }
                }
                for (int m = 0; m < grp_sz[g1]; m++) {
                    int s = grp_members[g1][m];
                    mp[s] = c2;
                    obs[c1] -= sym_freq[s]; hc[c1]--;
                    obs[c2] += sym_freq[s]; hc[c2]++;
                }
                for (int m = 0; m < grp_sz[g2]; m++) {
                    int s = grp_members[g2][m];
                    mp[s] = c1;
                    obs[c2] -= sym_freq[s]; hc[c2]--;
                    obs[c1] += sym_freq[s]; hc[c1]++;
                }
                stamp2++;
                for (int m = 0; m < grp_sz[g1]; m++) {
                    int s = grp_members[g1][m];
                    for (int p = sym_fg_off[s]; p < sym_fg_off[s+1]; p++) {
                        int fi = sym_fg[p];
                        if (seen_fg2[fi] != stamp2) { seen_fg2[fi] = stamp2; new_sub += score_fg_at(fi, mp); }
                    }
                }
                for (int m = 0; m < grp_sz[g2]; m++) {
                    int s = grp_members[g2][m];
                    for (int p = sym_fg_off[s]; p < sym_fg_off[s+1]; p++) {
                        int fi = sym_fg[p];
                        if (seen_fg2[fi] != stamp2) { seen_fg2[fi] = stamp2; new_sub += score_fg_at(fi, mp); }
                    }
                }
                double n_ll = cur_ll + (new_sub - old_sub);
                double n_pen = kl_pen_only(obs, hc, total_toks, kl_w, max_hom, hom_pen);
                double n_sc = n_ll - n_pen;
                if (n_sc >= cur_sc || urand(&seed) < exp((n_sc - cur_sc) / T)) {
                    cur_ll = n_ll; cur_pen = n_pen; cur_sc = n_sc;
                    if (cur_sc > br_sc) { br_sc = cur_sc; br_ll = cur_ll; memcpy(br_mp, mp, sizeof(int)*n_sym); }
                } else {
                    for (int m = 0; m < grp_sz[g1]; m++) {
                        int s = grp_members[g1][m];
                        mp[s] = c1;
                        obs[c2] -= sym_freq[s]; hc[c2]--;
                        obs[c1] += sym_freq[s]; hc[c1]++;
                    }
                    for (int m = 0; m < grp_sz[g2]; m++) {
                        int s = grp_members[g2][m];
                        mp[s] = c2;
                        obs[c1] -= sym_freq[s]; hc[c1]--;
                        obs[c2] += sym_freq[s]; hc[c2]++;
                    }
                }
            }
        }
        if (br_sc > best_global) {
            best_global = br_sc;
            best_ll_global = br_ll;
            memcpy(best_mp, br_mp, sizeof(int) * n_sym);
        }
    }

    printf("BEST_OBJ %.4f BEST_LL %.4f N_FG %d LL_PER_FG %.4f\n", best_global, best_ll_global, n_valid_fg, best_ll_global / n_valid_fg);
    for (int s = 0; s < n_sym; s++) {
        printf("%d%s", best_mp[s], (s + 1 == n_sym) ? "\n" : " ");
    }
    return 0;
}
