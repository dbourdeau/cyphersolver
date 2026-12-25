/* lm.h : table de n-grammes de lettres (log-probabilites), lissage interpole
   comme le solve.c du lot pekin1900-russe. Indice base K : g = ((a*K+b)*K+c)...
   Le .bin : un octet par lettre (0..K-1), 255 = frontiere de document. */
#ifndef LM_H
#define LM_H
#pragma clang diagnostic ignored "-Wunused-function"
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <math.h>
#include <stdint.h>
#include <time.h>

static long ipow(long b, int e) { long r = 1; while (e--) r *= b; return r; }

static float *lm_build(const char *path, int K, int O, long *size_out) {
    FILE *f = fopen(path, "rb");
    if (!f) { fprintf(stderr, "lm: %s introuvable\n", path); exit(2); }
    fseek(f, 0, SEEK_END); long nl = ftell(f); rewind(f);
    unsigned char *d = malloc(nl);
    if (fread(d, 1, nl, f) != (size_t)nl) { fprintf(stderr, "lm: lecture\n"); exit(2); }
    fclose(f);
    static const float kk[9] = {0, 1, 1, 3, 6, 8, 10, 12, 14};
    float *pv = NULL; long sz = 1;
    for (int o = 1; o <= O; o++) {
        long s2 = sz * K;
        uint32_t *ct = calloc(s2, 4), *cx = calloc(sz, 4);
        long run = 0, h = 0;
        for (long i = 0; i < nl; i++) {
            if (d[i] >= K) { run = 0; h = 0; continue; }
            h = (h * K + d[i]) % s2; run++;
            if (run >= o) { ct[h]++; cx[h / K]++; }
        }
        float *q = malloc(s2 * 4);
        float k = kk[o];
        for (long g = 0; g < s2; g++) {
            float bp = (o == 1) ? 1.0f / K : pv[g % sz];
            q[g] = (ct[g] + k * bp) / (cx[g / K] + k);
        }
        free(pv); pv = q; sz = s2; free(ct); free(cx);
    }
    for (long g = 0; g < sz; g++) pv[g] = logf(pv[g]);
    free(d);
    if (size_out) *size_out = sz;
    return pv;
}

/* frequences des lettres du corpus */
static void lm_unigram(const char *path, int K, double *p) {
    FILE *f = fopen(path, "rb"); long n = 0; int c; for (int i = 0; i < K; i++) p[i] = 1;
    while ((c = fgetc(f)) != EOF) if (c < K) { p[c]++; n++; }
    fclose(f); for (int i = 0; i < K; i++) p[i] /= (n + K);
}

/* lecture de .sym (UTF-8) -> tableau de chaines d'une lettre */
static int lm_sym(const char *path, char out[][8]) {
    FILE *f = fopen(path, "rb"); if (!f) return 0;
    unsigned char b[512]; int n = fread(b, 1, 511, f); fclose(f);
    int k = 0;
    for (int i = 0; i < n;) {
        int l = b[i] < 0x80 ? 1 : b[i] < 0xE0 ? 2 : b[i] < 0xF0 ? 3 : 4;
        if (b[i] == '\n' || b[i] == '\r') { i++; continue; }
        memcpy(out[k], b + i, l); out[k][l] = 0; k++; i += l;
    }
    return k;
}

/* generateur xorshift, graine deterministe par (graine, depart) */
typedef struct { uint64_t s; } rng_t;
static inline uint32_t rnd(rng_t *r) { r->s ^= r->s << 13; r->s ^= r->s >> 7; r->s ^= r->s << 17; return (uint32_t)(r->s >> 16); }
static inline double unif(rng_t *r) { return (rnd(r) & 0xffffffu) / 16777216.0; }
static void rng_seed(rng_t *r, long seed, long restart) {
    r->s = (uint64_t)seed * 2654435761ULL + (uint64_t)restart * 0x9E3779B97F4A7C15ULL + 88172645463325252ULL;
    for (int i = 0; i < 20; i++) rnd(r);
}
static double now(void) { struct timespec t; clock_gettime(CLOCK_MONOTONIC, &t); return t.tv_sec + t.tv_nsec * 1e-9; }
#endif
