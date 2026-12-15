// Joint Sign + Code-Group Simulated Annealer (probe_wsa.c) for BnF Espagnol 318 no. 93
// Supports:
//   1. Homophonic single letters + multi-char digraph/syllable units (UNIT)
//   2. Budget-constrained NULL signs (MAX_NUL_TYPES, MAX_NUL_TOKS) normalized per active token
//   3. Fixed signs (FIXS) and fixed groups (FIX)
// Compile: cc -O3 -o probe_wsa probe_wsa.c -lm
// Usage:   ./probe_wsa lm_file task_file iters restarts seed unk_cost hw max_nul_types max_nul_toks
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <math.h>

#define MAXN 4500
#define MAXW 2500
#define MAXU 256
#define MAXS 256
#define MAXG 512

static float *lp[6];
static int K, S, G, W, N;
static int tok[MAXN];
static int wl[MAXW], wd[MAXW][28];
static int ul[MAXU], ud[MAXU][6], U;
static int fixs[MAXS], fixg[MAXG];
static int ns[MAXS], ng[MAXG];
static double UNK = -12.0, HW = 1.0;
static int MAX_NUL_TYPES = 0, MAX_NUL_TOKS = 0;

static unsigned long long rs;
static inline double ur(void) {
    rs ^= rs << 13; rs ^= rs >> 7; rs ^= rs << 17;
    return (rs >> 11) * (1.0 / 9007199254740992.0);
}
static inline int ri(int n) { return (int)(ur() * n); }

static int count_nul_types(const int *sm) {
    int c = 0;
    for (int q = 0; q < S; q++) if (sm[q] == U) c++;
    return c;
}
static int count_nul_toks(const int *sm) {
    int c = 0;
    for (int q = 0; q < S; q++) if (sm[q] == U) c += ns[q];
    return c;
}

static double score(const int *sm, const int *gw) {
    int c[4], cl = 0;
    double s = 0.0;
    int nul_toks = 0;

    #define PUSH(x) do { if (cl < 4) c[cl++] = (x); else { c[0]=c[1]; c[1]=c[2]; c[2]=c[3]; c[3]=(x); } } while(0)
    #define LP(x) ({ int o = cl + 1; long idx = 0; for (int q = 0; q < cl; q++) idx = idx * K + c[q]; idx = idx * K + (x); lp[o][idx]; })

    for (int i = 0; i < N; i++) {
        int t = tok[i];
        if (t < S) {
            int u = sm[t];
            if (u == U) {
                nul_toks++;
            } else {
                for (int j = 0; j < ul[u]; j++) {
                    int x = ud[u][j];
                    s += LP(x);
                    PUSH(x);
                }
            }
        } else {
            int w = gw[t - S];
            if (w == W) {
                s += UNK;
                cl = 0;
            } else {
                for (int j = 0; j < wl[w]; j++) {
                    int x = wd[w][j];
                    s += LP(x);
                    PUSH(x);
                }
            }
        }
    }

    static double Nu[MAXU + 2], Mw[MAXW + 2];
    for (int u = 0; u <= U; u++) Nu[u] = 0.0;
    for (int w = 0; w <= W; w++) Mw[w] = 0.0;
    for (int q = 0; q < S; q++) if (sm[q] != U) Nu[sm[q]] += ns[q];
    for (int g = 0; g < G; g++) if (gw[g] != W) Mw[gw[g]] += ng[g];

    double e = 0.0;
    for (int q = 0; q < S; q++) {
        if (sm[q] != U && ns[q] > 0) e += ns[q] * log((double)ns[q] / Nu[sm[q]]);
    }
    for (int g = 0; g < G; g++) {
        if (gw[g] != W && ng[g] > 0) e += ng[g] * log((double)ng[g] / Mw[gw[g]]);
    }
    double tot = s + HW * e;
    int active = N - nul_toks;
    if (active < N / 2) return -1e18;
    return tot * ((double)N / (double)active);
}

int main(int argc, char **argv) {
    FILE *f = fopen(argv[1], "rb");
    if (!f) { perror("lm"); return 1; }
    for (int o = 1, sz = 22; o <= 5; o++, sz *= 22) {
        lp[o] = malloc(sizeof(float) * sz);
        if (fread(lp[o], 4, sz, f) != (size_t)sz) { fprintf(stderr, "bad lm\n"); return 1; }
    }
    fclose(f);

    f = fopen(argv[2], "r");
    if (!f) { perror("task"); return 1; }
    if (fscanf(f, "%d %d %d %d %d", &K, &S, &G, &W, &N) != 5) return 1;
    for (int i = 0; i < N; i++) {
        fscanf(f, "%d", &tok[i]);
        if (tok[i] < S) ns[tok[i]]++; else ng[tok[i] - S]++;
    }
    for (int w = 0; w < W; w++) {
        fscanf(f, "%d", &wl[w]);
        for (int j = 0; j < wl[w]; j++) fscanf(f, "%d", &wd[w][j]);
    }
    U = K;
    for (int u = 0; u < K; u++) { ul[u] = 1; ud[u][0] = u; }
    for (int g = 0; g < G; g++) fixg[g] = -1;
    for (int q = 0; q < MAXS; q++) fixs[q] = -1;

    char kw[16];
    int g, w;
    while (fscanf(f, "%15s", kw) == 1) {
        if (!strcmp(kw, "FIX")) { fscanf(f, "%d %d", &g, &w); fixg[g] = w; }
        else if (!strcmp(kw, "FIXS")) { fscanf(f, "%d %d", &g, &w); fixs[g] = w; }
        else if (!strcmp(kw, "UNIT")) {
            fscanf(f, "%d", &ul[U]);
            for (int j = 0; j < ul[U]; j++) fscanf(f, "%d", &ud[U][j]);
            U++;
        }
    }
    fclose(f);

    long iters = atol(argv[3]);
    int R = atoi(argv[4]);
    rs = atoll(argv[5]) * 2654435761ULL + 17ULL;
    if (argc > 6) UNK = atof(argv[6]);
    if (argc > 7) HW = atof(argv[7]);
    if (argc > 8) MAX_NUL_TYPES = atoi(argv[8]);
    if (argc > 9) MAX_NUL_TOKS = atoi(argv[9]);

    int sm[MAXS], gw[MAXG], bsm[MAXS], bgw[MAXG];
    double best = -1e18;

    for (int r = 0; r < R; r++) {
        for (int s = 0; s < S; s++) sm[s] = (fixs[s] >= 0) ? fixs[s] : ri(K);
        for (int q = 0; q < G; q++) gw[q] = (fixg[q] >= 0) ? fixg[q] : W;

        double cur = score(sm, gw);
        double T0 = fabs(cur) / N * 0.55;

        for (long it = 0; it < iters; it++) {
            double frac = (double)it / (double)iters;
            double T = T0 * pow(1.0 - frac, 1.3) + 0.015;
            int kind = ri(10);
            if (kind < 6) {
                int a = ri(S);
                if (fixs[a] >= 0) continue;
                int oa = sm[a];
                int nu;
                double u_r = ur();
                if (MAX_NUL_TYPES > 0 && u_r < 0.08) {
                    nu = U;
                } else if (U > K && frac > 0.25 && u_r < 0.40) {
                    nu = K + ri(U - K);
                } else {
                    nu = ri(K);
                }
                if (nu == oa) continue;
                sm[a] = nu;
                if (nu == U) {
                    if (count_nul_types(sm) > MAX_NUL_TYPES || count_nul_toks(sm) > MAX_NUL_TOKS) {
                        sm[a] = oa;
                        continue;
                    }
                }
                double ns_val = score(sm, gw);
                if (ns_val >= cur || ur() < exp((ns_val - cur) / T)) cur = ns_val;
                else sm[a] = oa;
            } else if (kind < 7) {
                int a = ri(S), b = ri(S);
                if (a == b || fixs[a] >= 0 || fixs[b] >= 0) continue;
                int oa = sm[a], ob = sm[b];
                sm[a] = ob; sm[b] = oa;
                if (count_nul_toks(sm) > MAX_NUL_TOKS) { sm[a] = oa; sm[b] = ob; continue; }
                double ns_val = score(sm, gw);
                if (ns_val >= cur || ur() < exp((ns_val - cur) / T)) cur = ns_val;
                else { sm[a] = oa; sm[b] = ob; }
            } else {
                int a = ri(G);
                if (fixg[a] >= 0) continue;
                int oa = gw[a];
                int r2 = ri(4);
                int nw = (r2 == 0) ? W : ((r2 == 1) ? ri(W) : (int)(pow(ur(), 2.8) * W));
                if (nw == oa) continue;
                gw[a] = nw;
                double ns_val = score(sm, gw);
                if (ns_val >= cur || ur() < exp((ns_val - cur) / T)) cur = ns_val;
                else gw[a] = oa;
            }
        }
        if (cur > best) {
            best = cur;
            memcpy(bsm, sm, sizeof(sm));
            memcpy(bgw, gw, sizeof(gw));
        }
    }
    printf("BEST %.4f PER_TOK %.4f NUL_TOKS %d\nSM", best, best / N, count_nul_toks(bsm));
    for (int s = 0; s < S; s++) printf(" %d", bsm[s]);
    printf("\nGW");
    for (int q = 0; q < G; q++) printf(" %d", bgw[q]);
    printf("\n");
    return 0;
}
