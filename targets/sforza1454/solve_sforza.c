#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <math.h>
#include <stdint.h>

#define ALPHA 21
#define N5 (21*21*21*21*21)

static const char *LETTERS = "abcdefghilmnopqrstuxz";
static float lp5[N5];
static float lp1[ALPHA];
static float lp2[ALPHA * ALPHA];
static float lp3[ALPHA * ALPHA * ALPHA];
static float lp4[ALPHA * ALPHA * ALPHA * ALPHA];
static double target_freq[ALPHA];

static int char_to_idx(char c) {
    const char *p = strchr(LETTERS, c);
    return p ? (int)(p - LETTERS) : -1;
}

static uint64_t rng_state = 0x123456789abcdef0ULL;
static inline uint64_t xorshift64(void) {
    uint64_t x = rng_state;
    x ^= x << 13;
    x ^= x >> 7;
    x ^= x << 17;
    rng_state = x;
    return x;
}
static inline double urand(void) {
    return (xorshift64() >> 11) * (1.0 / 9007199254740992.0);
}

#define MAX_TOKS 4096
#define MAX_TYPES 128

static int stream[MAX_TOKS];
static int n_stream = 0;
static int active_toks = 0;
static char type_name[MAX_TYPES][16];
static int type_cnt[MAX_TYPES];
static int max_hom[ALPHA + 1];
static int n_types = 0;

static int get_type(const char *s) {
    for (int i = 0; i < n_types; i++) {
        if (strcmp(type_name[i], s) == 0) return i;
    }
    strncpy(type_name[n_types], s, 15);
    type_name[n_types][15] = 0;
    type_cnt[n_types] = 0;
    return n_types++;
}

static void build_lm(const char *corpus_path) {
    FILE *f = fopen(corpus_path, "rb");
    if (!f) { perror("corpus"); exit(1); }
    fseek(f, 0, SEEK_END);
    long sz = ftell(f);
    fseek(f, 0, SEEK_SET);
    char *buf = malloc(sz + 1);
    fread(buf, 1, sz, f);
    fclose(f);

    int *c1 = calloc(ALPHA, sizeof(int));
    int *c2 = calloc(ALPHA*ALPHA, sizeof(int));
    int *c3 = calloc(ALPHA*ALPHA*ALPHA, sizeof(int));
    int *c4 = calloc(ALPHA*ALPHA*ALPHA*ALPHA, sizeof(int));
    int *c5 = calloc(N5, sizeof(int));

    long total = 0;
    int h0=-1, h1=-1, h2=-1, h3=-1;
    for (long i = 0; i < sz; i++) {
        int v = char_to_idx(buf[i]);
        if (v < 0) continue;
        total++;
        c1[v]++;
        if (h3 >= 0) c2[h3*ALPHA + v]++;
        if (h2 >= 0) c3[(h2*ALPHA + h3)*ALPHA + v]++;
        if (h1 >= 0) c4[((h1*ALPHA + h2)*ALPHA + h3)*ALPHA + v]++;
        if (h0 >= 0) c5[(((h0*ALPHA + h1)*ALPHA + h2)*ALPHA + h3)*ALPHA + v]++;
        h0 = h1; h1 = h2; h2 = h3; h3 = v;
    }
    free(buf);

    double p1_arr[ALPHA];
    for (int a = 0; a < ALPHA; a++) {
        p1_arr[a] = (c1[a] + 1.0) / (total + ALPHA);
        target_freq[a] = p1_arr[a];
        lp1[a] = (float)log(p1_arr[a]);
    }
    for (int a = 0; a < ALPHA; a++) {
        for (int b = 0; b < ALPHA; b++) {
            double p2 = 0.90 * ((c2[a*ALPHA + b] + 0.1) / (c1[a] + 0.1*ALPHA)) + 0.10 * p1_arr[b];
            lp2[a*ALPHA + b] = (float)log(p2);
        }
    }
    for (int a = 0; a < ALPHA; a++) {
        for (int b = 0; b < ALPHA; b++) {
            int n_ab = c2[a*ALPHA + b];
            double w3 = n_ab / (n_ab + 5.0);
            for (int c = 0; c < ALPHA; c++) {
                double p2_bc = exp(lp2[b*ALPHA + c]);
                double p3 = w3 * ((double)c3[(a*ALPHA + b)*ALPHA + c] / (n_ab > 0 ? n_ab : 1)) + (1.0 - w3) * p2_bc;
                lp3[(a*ALPHA + b)*ALPHA + c] = (float)log(p3);
            }
        }
    }
    for (int a = 0; a < ALPHA; a++) {
        for (int b = 0; b < ALPHA; b++) {
            for (int c = 0; c < ALPHA; c++) {
                int idx3 = (a*ALPHA + b)*ALPHA + c;
                int n_abc = c3[idx3];
                double w4 = n_abc / (n_abc + 5.0);
                for (int d = 0; d < ALPHA; d++) {
                    double p3_bcd = exp(lp3[(b*ALPHA + c)*ALPHA + d]);
                    double p4 = w4 * ((double)c4[idx3*ALPHA + d] / (n_abc > 0 ? n_abc : 1)) + (1.0 - w4) * p3_bcd;
                    lp4[idx3*ALPHA + d] = (float)log(p4);
                }
            }
        }
    }
    for (int idx4 = 0; idx4 < ALPHA*ALPHA*ALPHA*ALPHA; idx4++) {
        int bcd = idx4 % (ALPHA*ALPHA*ALPHA);
        int n_abcd = c4[idx4];
        double w5 = n_abcd / (n_abcd + 5.0);
        for (int e = 0; e < ALPHA; e++) {
            double p4_bcde = exp(lp4[bcd*ALPHA + e]);
            double p5 = w5 * ((double)c5[idx4*ALPHA + e] / (n_abcd > 0 ? n_abcd : 1)) + (1.0 - w5) * p4_bcde;
            lp5[idx4*ALPHA + e] = (float)log(p5);
        }
    }

    free(c1); free(c2); free(c3); free(c4); free(c5);
    fprintf(stderr, "Proper Jelinek-Mercer 5-gram LM built from %ld chars\n", total);
}

static double score_key(const int *key, int allow_null) {
    double sc = 0.0;
    int h0=-1, h1=-1, h2=-1, h3=-1;
    int lcnt[ALPHA + 1] = {0};
    int null_toks = 0;

    for (int i = 0; i < n_stream; i++) {
        int s = stream[i];
        if (s < 0) {
            h0 = h1 = h2 = h3 = -1;
            continue;
        }
        int v = key[s];
        lcnt[v]++;
        if (v == 21) {
            null_toks++;
            continue;
        }
        if (h3 < 0) sc += lp1[v];
        else if (h2 < 0) sc += lp2[h3*ALPHA + v];
        else if (h1 < 0) sc += lp3[(h2*ALPHA + h3)*ALPHA + v];
        else if (h0 < 0) sc += lp4[((h1*ALPHA + h2)*ALPHA + h3)*ALPHA + v];
        else sc += lp5[(((h0*ALPHA + h1)*ALPHA + h2)*ALPHA + h3)*ALPHA + v];
        h0 = h1; h1 = h2; h2 = h3; h3 = v;
    }
    int non_null = active_toks - null_toks;
    if (non_null < active_toks * 0.88) {
        return -1e12; // max 12% null tokens
    }
    if (allow_null) {
        sc += null_toks * (-2.65);
    }
    // Mild L1 unigram regularizer so it never collapses onto degenerate repeats
    double l1 = 0.0;
    for (int a = 0; a < ALPHA; a++) {
        double obs = (double)lcnt[a] / (non_null > 0 ? non_null : 1);
        l1 += fabs(obs - target_freq[a]);
    }
    sc -= 180.0 * l1;
    return sc;
}

int main(int argc, char **argv) {
    if (argc < 3) return 1;
    int allow_null = (argc >= 4) ? atoi(argv[3]) : 0;
    int shuffle_seed = (argc >= 5) ? atoi(argv[4]) : 0;
    build_lm(argv[1]);

    for (int a = 0; a < ALPHA; a++) {
        char c = LETTERS[a];
        if (c=='a'||c=='e'||c=='i'||c=='o'||c=='u') max_hom[a] = 6;
        else max_hom[a] = 4;
    }
    max_hom[21] = 4; // up to 4 null symbols

    FILE *tf = fopen(argv[2], "r");
    char tok[32];
    while (fscanf(tf, "%31s", tok) == 1) {
        if (strcmp(tok, "|") == 0 || strcmp(tok, "?") == 0) {
            stream[n_stream++] = -1;
        } else {
            int is_num = (tok[0] >= '1' && tok[0] <= '4' && tok[1] >= '0' && tok[1] <= '9' && tok[2] == 0);
            if (is_num) {
                stream[n_stream++] = -1;
            } else {
                int id = get_type(tok);
                type_cnt[id]++;
                stream[n_stream++] = id;
                active_toks++;
            }
        }
    }
    fclose(tf);

    if (shuffle_seed > 0) {
        rng_state = 9999991ULL * shuffle_seed;
        // Shuffle non-boundary tokens in place
        int idx[MAX_TOKS], m = 0;
        for (int i = 0; i < n_stream; i++) if (stream[i] >= 0) idx[m++] = i;
        for (int i = m - 1; i > 0; i--) {
            int j = (int)(xorshift64() % (i + 1));
            int t = stream[idx[i]]; stream[idx[i]] = stream[idx[j]]; stream[idx[j]] = t;
        }
    }

    fprintf(stderr, "Loaded %d stream (%d active), %d types\n", n_stream, active_toks, n_types);

    int best_global_key[MAX_TYPES];
    double best_global_sc = -1e18;
    int n_vals = allow_null ? 22 : 21;
    int restarts = 16;
    int steps = 250000;

    for (int r = 0; r < restarts; r++) {
        rng_state = 0x9e3779b97f4a7c15ULL * (r + 1) + 77777ULL + shuffle_seed * 31337ULL;
        int key[MAX_TYPES], hcnt[ALPHA + 1] = {0};
        // Initialize top symbols spread across common letters
        for (int t = 0; t < n_types; t++) {
            int v;
            do { v = (int)(xorshift64() % ALPHA); } while (hcnt[v] >= max_hom[v]);
            key[t] = v;
            hcnt[v]++;
        }
        double cur = score_key(key, allow_null);
        double best_r = cur;
        int best_r_key[MAX_TYPES];
        memcpy(best_r_key, key, sizeof(key));

        double t_start = 80.0, t_end = 0.15;
        for (int step = 0; step < steps; step++) {
            double temp = t_start * pow(t_end / t_start, (double)step / steps);
            int mv = step & 7;
            if (mv == 0) {
                // Whole letter-class swap: swap all symbols assigned to L1 and L2!
                int l1 = (int)(xorshift64() % ALPHA);
                int l2 = (int)(xorshift64() % ALPHA);
                if (l1 == l2 || hcnt[l1] > max_hom[l2] || hcnt[l2] > max_hom[l1]) continue;
                for (int t = 0; t < n_types; t++) {
                    if (key[t] == l1) key[t] = l2;
                    else if (key[t] == l2) key[t] = l1;
                }
                int th = hcnt[l1]; hcnt[l1] = hcnt[l2]; hcnt[l2] = th;
                double nxt = score_key(key, allow_null);
                double diff = nxt - cur;
                if (diff >= 0 || urand() < exp(diff / temp)) {
                    cur = nxt;
                    if (cur > best_r) { best_r = cur; memcpy(best_r_key, key, sizeof(key)); }
                } else {
                    for (int t = 0; t < n_types; t++) {
                        if (key[t] == l1) key[t] = l2;
                        else if (key[t] == l2) key[t] = l1;
                    }
                    th = hcnt[l1]; hcnt[l1] = hcnt[l2]; hcnt[l2] = th;
                }
            } else if (mv == 1 || mv == 2) {
                int a = (int)(xorshift64() % n_types);
                int b = (int)(xorshift64() % n_types);
                if (key[a] == key[b]) continue;
                int tmp = key[a]; key[a] = key[b]; key[b] = tmp;
                double nxt = score_key(key, allow_null);
                double diff = nxt - cur;
                if (diff >= 0 || urand() < exp(diff / temp)) {
                    cur = nxt;
                    if (cur > best_r) { best_r = cur; memcpy(best_r_key, key, sizeof(key)); }
                } else {
                    tmp = key[a]; key[a] = key[b]; key[b] = tmp;
                }
            } else {
                int a = (int)(xorshift64() % n_types);
                int old = key[a];
                int nv = (int)(xorshift64() % n_vals);
                if (nv == old || hcnt[nv] >= max_hom[nv]) continue;
                key[a] = nv; hcnt[old]--; hcnt[nv]++;
                double nxt = score_key(key, allow_null);
                double diff = nxt - cur;
                if (diff >= 0 || urand() < exp(diff / temp)) {
                    cur = nxt;
                    if (cur > best_r) { best_r = cur; memcpy(best_r_key, key, sizeof(key)); }
                } else {
                    key[a] = old; hcnt[nv]--; hcnt[old]++;
                }
            }
        }
        fprintf(stderr, "Restart %2d: best = %.2f\n", r, best_r);
        if (best_r > best_global_sc) {
            best_global_sc = best_r;
            memcpy(best_global_key, best_r_key, sizeof(best_r_key));
        }
    }

    printf("BEST_SCORE %.4f\n", best_global_sc);
    for (int t = 0; t < n_types; t++) {
        char ch = (best_global_key[t] == 21) ? '_' : LETTERS[best_global_key[t]];
        printf("KEY\t%s\t%c\t%d\n", type_name[t], ch, type_cnt[t]);
    }
    return 0;
}
