/* Annealing for a homophonic cipher: every sign gets one of 24 letters, score = mean log10 probability of 5-letter sequences. Called by solve.py.
   solve MODEL SIGNS SEED STARTS STEPS SHUFFLE(0|1)   prints for each start: score, key (one letter per sign number) */
#include <stdio.h>
#include <stdlib.h>
#include <math.h>
#include <string.h>
#define A 24
static float *lm; static int s[5000], n, K, key[200], occ[200][400], cn[200], stamp[5000], st;
static unsigned long long x;
static unsigned rnd(void) { x ^= x << 13; x ^= x >> 7; x ^= x << 17; return (unsigned)(x >> 20); }
static double u01(void) { return (rnd() & 0xffffff) / 16777216.0; }
static double at(int i) { int k = 0; for (int j = i - 4; j <= i; j++) k = k * A + key[s[j]]; return lm[k]; }
static double total(void) { double t = 0; for (int i = 4; i < n; i++) t += at(i); return t; }
static double part(int a, int b) {
    double t = 0; st++;
    for (int q = 0; q < 2; q++) { int c = q ? b : a; if (c < 0) continue;
        for (int o = 0; o < cn[c]; o++) { int p = occ[c][o];
            for (int i = p < 4 ? 4 : p; i <= p + 4 && i < n; i++) if (stamp[i] != st) { stamp[i] = st; t += at(i); } } }
    return t; }
int main(int c, char **v) {
    if (c < 7) return 1;
    lm = malloc(sizeof(float) * A * A * A * A * A);
    FILE *f = fopen(v[1], "rb"); if (!f || fread(lm, 4, A * A * A * A * A, f) != A * A * A * A * A) return 2; fclose(f);
    f = fopen(v[2], "r"); while (n < 5000 && fscanf(f, "%d", &s[n]) == 1) { if (s[n] + 1 > K) K = s[n] + 1; n++; } fclose(f);
    x = 88172645463325252ULL ^ ((unsigned long long)atoi(v[3]) * 2654435761ULL); for (int i = 0; i < 50; i++) rnd();
    int starts = atoi(v[4]); long steps = atol(v[5]);
    if (atoi(v[6])) for (int i = n - 1; i > 0; i--) { int j = rnd() % (i + 1), t = s[i]; s[i] = s[j]; s[j] = t; }
    for (int i = 0; i < n; i++) occ[s[i]][cn[s[i]]++] = i;
    const char *al = "abcdefghiklmnopqrstuvxyz", *fr = "aaaaaeeeeeooooosssrrrniiidduuutttmmcclpvqhfgbzx"; int nf = strlen(fr);
    for (int r = 0; r < starts; r++) {
        int bk[200]; for (int k = 0; k < K; k++) key[k] = strchr(al, fr[rnd() % nf]) - al;
        double cur = total(), best = cur; memcpy(bk, key, sizeof key);
        for (long i = 0; i < steps; i++) {
            double T = 25.0 * pow(0.05, (double)i / steps); int a = rnd() % K, b = -1, oa = key[a], ob = 0, q = 0;
            if ((rnd() & 3) == 0) { b = rnd() % K; if (b == a || key[b] == oa) continue; ob = key[b]; }
            else { q = rnd() % A; if (q == oa) continue; }
            double o = part(a, b); if (b >= 0) { key[a] = ob; key[b] = oa; } else key[a] = q;
            double d = part(a, b) - o;
            if (d >= 0 || u01() < exp(d * 2.3026 / T)) { cur += d; if (cur > best + 1e-6) { best = cur; memcpy(bk, key, sizeof key); } }
            else { key[a] = oa; if (b >= 0) key[b] = ob; } }
        printf("%.4f ", best / (n - 4)); for (int k = 0; k < K; k++) putchar(al[bk[k]]); putchar('\n'); }
    return 0; }
