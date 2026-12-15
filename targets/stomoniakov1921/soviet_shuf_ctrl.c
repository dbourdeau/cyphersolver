// soviet_shuf_ctrl.c - Run full SA+Polish solver on real ciphertext vs N_SHUF=100 shuffled ciphertexts
// Compile: clang -O3 -march=native -pthread soviet_shuf_ctrl.c -o soviet_shuf_ctrl -lm
#include <ctype.h>
#include <math.h>
#include <pthread.h>
#include <stdint.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>

#define MAX_LEN 2048
#define MAX_W 64

static float LLR1[32], LLR2[1024], LLR3[32768], LLR4[1048576];
static float *LLR5 = NULL;

static int load_llr(const char *path) {
    FILE *f = fopen(path, "rb");
    if (!f) return -1;
    float t1[26];
    if (fread(t1, sizeof(float), 26, f) != 26) return -1;
    for (int a = 0; a < 26; a++) LLR1[a] = t1[a];
    float *t2 = malloc(26 * 26 * 4);
    if (fread(t2, 4, 26 * 26, f) != 26 * 26) return -1;
    for (int a = 0; a < 26; a++) for (int b = 0; b < 26; b++) LLR2[(a << 5) | b] = t2[a * 26 + b];
    free(t2);
    size_t n3 = 26 * 26 * 26, idx = 0;
    float *t3 = malloc(n3 * 4);
    if (fread(t3, 4, n3, f) != n3) return -1;
    for (int a = 0; a < 26; a++) for (int b = 0; b < 26; b++) for (int c = 0; c < 26; c++) LLR3[(a << 10) | (b << 5) | c] = t3[idx++];
    free(t3);
    size_t n4 = 26ULL * 26 * 26 * 26; idx = 0;
    float *t4 = malloc(n4 * 4);
    if (fread(t4, 4, n4, f) != n4) return -1;
    for (int a = 0; a < 26; a++) for (int b = 0; b < 26; b++) for (int c = 0; c < 26; c++) for (int d = 0; d < 26; d++) LLR4[(a << 15) | (b << 10) | (c << 5) | d] = t4[idx++];
    free(t4);
    size_t n5 = 26ULL * 26 * 26 * 26 * 26; idx = 0;
    float *t5 = malloc(n5 * 4);
    if (fread(t5, 4, n5, f) != n5) return -1;
    LLR5 = calloc(1ULL << 25, 4);
    for (uint32_t a = 0; a < 26; a++) for (uint32_t b = 0; b < 26; b++) for (uint32_t c = 0; c < 26; c++) for (uint32_t d = 0; d < 26; d++) for (uint32_t e = 0; e < 26; e++) LLR5[(a << 20) | (b << 15) | (c << 10) | (d << 5) | e] = t5[idx++];
    free(t5); fclose(f); return 0;
}

static inline uint64_t xorshift64(uint64_t *s) { uint64_t x = *s; x ^= x << 13; x ^= x >> 7; x ^= x << 17; *s = x; return x; }
static inline double rand01(uint64_t *s) { return (xorshift64(s) >> 11) * (1.0 / 9007199254740992.0); }
static inline int rand_int(uint64_t *s, int n) { return (int)(xorshift64(s) % (uint64_t)n); }

static inline double eval4(const int8_t *ct, int n, int w, const int *order) {
    int h = n / w, r = n % w, st[MAX_W], cur = 0;
    for (int k = 0; k < w; k++) { int c = order[k]; st[c] = cur; cur += h + (c < r ? 1 : 0); }
    double sum = 0.0; int known = 0, clen = 0; uint32_t ctx = 0;
    for (int i = 0; i < n; i++) {
        int v = ct[st[i % w] + (i / w)];
        if (v < 0) { clen = 0; ctx = 0; }
        else {
            ctx = ((ctx << 5) | (uint32_t)v) & 0xFFFFFU; clen++;
            if (clen == 1) sum += LLR1[v]; else if (clen == 2) sum += LLR2[ctx & 0x3FFU]; else if (clen == 3) sum += LLR3[ctx & 0x7FFFU]; else sum += LLR4[ctx];
            known++;
        }
    }
    return sum / (double)known;
}

static inline double eval5(const int8_t *ct, int n, int w, const int *order) {
    int h = n / w, r = n % w, st[MAX_W], cur = 0;
    for (int k = 0; k < w; k++) { int c = order[k]; st[c] = cur; cur += h + (c < r ? 1 : 0); }
    double sum = 0.0; int known = 0, clen = 0; uint32_t ctx = 0;
    for (int i = 0; i < n; i++) {
        int v = ct[st[i % w] + (i / w)];
        if (v < 0) { clen = 0; ctx = 0; }
        else {
            ctx = ((ctx << 5) | (uint32_t)v) & 0x1FFFFFFU; clen++;
            if (clen == 1) sum += LLR1[v]; else if (clen == 2) sum += LLR2[ctx & 0x3FFU]; else if (clen == 3) sum += LLR3[ctx & 0x7FFFU]; else if (clen == 4) sum += LLR4[ctx & 0xFFFFFU]; else sum += LLR5[ctx];
            known++;
        }
    }
    return sum / (double)known;
}

static void o2r(const int *o, int *r, int w) { for (int i = 0; i < w; i++) r[o[i]] = i; }
static void r2o(const int *r, int *o, int w) { for (int c = 0; c < w; c++) o[r[c]] = c; }

static void apply_move(int *arr, int w, uint64_t *rng) {
    double m = rand01(rng);
    if (m < 0.45) {
        int a = rand_int(rng, w), b = rand_int(rng, w - 1); if (b >= a) b++;
        int t = arr[a]; arr[a] = arr[b]; arr[b] = t;
    } else if (m < 0.85) {
        int l = 1 + rand_int(rng, w / 2 > 0 ? w / 2 : 1);
        int a = rand_int(rng, w - l + 1), b = rand_int(rng, w - l + 1);
        if (a == b) return;
        int tmp[MAX_W]; memcpy(tmp, arr + a, l * 4);
        if (b < a) memmove(arr + b + l, arr + b, (a - b) * 4); else memmove(arr + a, arr + a + l, (b - a) * 4);
        memcpy(arr + b, tmp, l * 4);
    } else {
        int l = 2 + rand_int(rng, w / 2 > 1 ? w / 2 - 1 : 1); if (l > w) l = w;
        int a = rand_int(rng, w - l + 1);
        for (int i = 0; i < l / 2; i++) { int t = arr[a + i]; arr[a + i] = arr[a + l - 1 - i]; arr[a + l - 1 - i] = t; }
    }
}

static double solve_full(const int8_t *ct, int n, int w, int iters, int restarts, uint64_t seed) {
    double gbest = -999.0; int best_o[MAX_W];
    for (int rs = 0; rs < restarts; rs++) {
        uint64_t rng = 1099511628211ULL * (seed * 131ULL + (uint64_t)rs + 1ULL) + 987654321ULL;
        int o[MAX_W], loc_o[MAX_W];
        for (int i = 0; i < w; i++) o[i] = i;
        for (int i = w - 1; i > 0; i--) { int j = rand_int(&rng, i + 1); int t = o[i]; o[i] = o[j]; o[j] = t; }
        double cur = eval4(ct, n, w, o), lbest = cur; memcpy(loc_o, o, w * 4);
        for (int it = 0; it < iters; it++) {
            double temp = 0.12 * pow(0.001 / 0.12, (double)it / iters);
            int cand[MAX_W];
            if (rand01(&rng) < 0.5) { memcpy(cand, o, w * 4); apply_move(cand, w, &rng); }
            else { int rk[MAX_W]; o2r(o, rk, w); apply_move(rk, w, &rng); r2o(rk, cand, w); }
            double sc = eval4(ct, n, w, cand), d = sc - cur;
            if (d >= 0.0 || rand01(&rng) < exp(d / temp)) {
                cur = sc; memcpy(o, cand, w * 4);
                if (cur > lbest) { lbest = cur; memcpy(loc_o, o, w * 4); }
            }
        }
        if (lbest > gbest) { gbest = lbest; memcpy(best_o, loc_o, w * 4); }
    }
    // Polish with eval4 then eval5
    double cur = eval5(ct, n, w, best_o);
    int imp = 1, g = 0;
    while (imp && g++ < 8) {
        imp = 0;
        for (int sp = 0; sp < 2; sp++) {
            int s[MAX_W], cand[MAX_W], to[MAX_W];
            if (sp == 0) o2r(best_o, s, w); else memcpy(s, best_o, w * 4);
            for (int a = 0; a < w; a++) for (int b = a + 1; b < w; b++) {
                memcpy(cand, s, w * 4); int t = cand[a]; cand[a] = cand[b]; cand[b] = t;
                if (sp == 0) r2o(cand, to, w); else memcpy(to, cand, w * 4);
                double sc = eval5(ct, n, w, to);
                if (sc > cur + 1e-6) { cur = sc; memcpy(s, cand, w * 4); imp = 1; }
            }
            for (int l = 1; l <= 5 && l < w; l++) {
                for (int a = 0; a <= w - l; a++) {
                    int blk[MAX_W], rem[MAX_W];
                    memcpy(blk, s + a, l * 4);
                    memcpy(rem, s, a * 4);
                    memcpy(rem + a, s + a + l, (w - a - l) * 4);
                    for (int b = 0; b <= w - l; b++) {
                        if (b == a) continue;
                        memcpy(cand, rem, b * 4);
                        memcpy(cand + b, blk, l * 4);
                        memcpy(cand + b + l, rem + b, (w - l - b) * 4);
                        if (sp == 0) r2o(cand, to, w); else memcpy(to, cand, w * 4);
                        double sc = eval5(ct, n, w, to);
                        if (sc > cur + 1e-6) { cur = sc; memcpy(s, cand, w * 4); imp = 1; goto nx_l; }
                    }
                }
                nx_l:;
            }
            if (sp == 0) r2o(s, best_o, w); else memcpy(best_o, s, w * 4);
        }
    }
    return cur;
}

static int8_t BASE[MAX_LEN];
static int BLEN = 0, G_W = 20, G_PRE = 0, G_TAIL = 0, N_SHUF = 100, NEXT_I = 0;
static double SHUF_SC[256];
static pthread_mutex_t LK = PTHREAD_MUTEX_INITIALIZER;

static void *wfn(void *arg) {
    (void)arg;
    while (1) {
        pthread_mutex_lock(&LK); int idx = NEXT_I++; pthread_mutex_unlock(&LK);
        if (idx >= N_SHUF) break;
        int n = G_PRE + BLEN + G_TAIL;
        int8_t ct[MAX_LEN], pool[MAX_LEN]; int nk = 0;
        for (int i = 0; i < BLEN; i++) if (BASE[i] >= 0) pool[nk++] = BASE[i];
        uint64_t sr = 1234567ULL + (uint64_t)idx * 98765ULL;
        for (int i = nk - 1; i > 0; i--) { int j = rand_int(&sr, i + 1); int8_t t = pool[i]; pool[i] = pool[j]; pool[j] = t; }
        for (int i = 0; i < G_PRE; i++) ct[i] = -1;
        int kp = 0;
        for (int i = 0; i < BLEN; i++) ct[G_PRE + i] = (BASE[i] < 0) ? -1 : pool[kp++];
        for (int i = 0; i < G_TAIL; i++) ct[G_PRE + BLEN + i] = -1;
        SHUF_SC[idx] = solve_full(ct, n, G_W, 100000, 10, (uint64_t)(idx + 500));
    }
    return NULL;
}

int main(int argc, char **argv) {
    if (argc < 6) return 1;
    if (load_llr(argv[1]) != 0) return 1;
    FILE *f = fopen(argv[2], "r"); if (!f) return 1;
    int ch; BLEN = 0;
    while ((ch = fgetc(f)) != EOF && BLEN < MAX_LEN) {
        if (isalpha(ch)) BASE[BLEN++] = (int8_t)(tolower(ch) - 'a');
        else if (ch == '?') BASE[BLEN++] = -1;
    }
    fclose(f);
    G_W = atoi(argv[3]); G_PRE = atoi(argv[4]); G_TAIL = atoi(argv[5]);
    N_SHUF = (argc > 6) ? atoi(argv[6]) : 100;

    int n = G_PRE + BLEN + G_TAIL;
    int8_t rct[MAX_LEN];
    for (int i = 0; i < G_PRE; i++) rct[i] = -1;
    memcpy(rct + G_PRE, BASE, BLEN);
    for (int i = 0; i < G_TAIL; i++) rct[G_PRE + BLEN + i] = -1;
    double real_sc = solve_full(rct, n, G_W, 100000, 10, 1ULL);

    NEXT_I = 0;
    pthread_t th[10];
    for (int t = 0; t < 10; t++) pthread_create(&th[t], NULL, wfn, NULL);
    for (int t = 0; t < 10; t++) pthread_join(th[t], NULL);

    double sum = 0, sum2 = 0, mx = -999;
    for (int i = 0; i < N_SHUF; i++) {
        sum += SHUF_SC[i]; sum2 += SHUF_SC[i] * SHUF_SC[i];
        if (SHUF_SC[i] > mx) mx = SHUF_SC[i];
    }
    double mean = sum / N_SHUF;
    double sd = sqrt(fmax(sum2 / N_SHUF - mean * mean, 1e-12));
    printf("SHUF_CTRL %s (W=%d pre=%d tail=%d, N_SHUF=%d): real=%+.4f | shuf mean=%+.4f sd=%.4f max=%+.4f | z=%.2f\n",
           argv[2], G_W, G_PRE, G_TAIL, N_SHUF, real_sc, mean, sd, mx, (real_sc - mean) / sd);
    return 0;
}
