/* solver.c — LJS 51 f. 30v.7, free decipherment by simulated annealing (piste 7b, PREREG_v1).
 *
 * Model: each sign class -> one of 28 Arabic letters (homophones allowed: at most MAXHOM classes per letter).
 * Score = LM + BETA * (attested words - unattested words) + MU * M
 *   LM  = sum of log10 P(c | 3 previous) over the decoded text with word boundaries (lm4.bin, al-Hilli's Diwan only)
 *   M   = number of complete wafir hemistichs scanned in one run (start at any word start; end free: the block is
 *         truncated, a leaf is lost after 30v). Scanner: see emit()/meter() below.
 *
 * usage: solver <ct.txt> <lm4.bin> <lex.txt> <seed> <restarts> <iters> <beta> <mu> <maxhom> [mode]
 *   mode "scan" : read hemistichs (lines of words, '|' separated, letter indices) from <ct.txt>, print 1/0 per line
 *                 (scans as exactly one wafir hemistich) — scanner check only.
 * Output (anneal): one line per restart: R <restart> <score> <lm> <att> <nwords> <M> key: <letter per class>
 *                  then D <decoded text>.
 */
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <math.h>
#include <stdint.h>

#define NS 29
#define SP 28
#define MAXS 400
#define MAXG 120
#define MAXC 64
typedef unsigned __int128 u128;

static float *LM;
static int ns, ng, nc;               /* signs, groups, classes */
static int sg[MAXS];                 /* class of sign i */
static int gstart[MAXG], glen[MAXG];
static double BETA, MU;
static int MAXHOM;

/* ---------- lexicon hash set ---------- */
#define HSZ (1 << 20)
static uint64_t *HT;
static uint64_t wkey(const int *w, int n) {
    uint64_t k = (uint64_t)n;
    for (int i = 0; i < n && i < 11; i++) k = k * 29 + (uint64_t)(w[i] + 1);
    return k ? k : 1;
}
static void hput(uint64_t k) {
    uint64_t h = (k * 0x9E3779B97F4A7C15ULL) >> 44;
    while (HT[h] && HT[h] != k) h = (h + 1) & (HSZ - 1);
    HT[h] = k;
}
static int hget(uint64_t k) {
    uint64_t h = (k * 0x9E3779B97F4A7C15ULL) >> 44;
    while (HT[h]) { if (HT[h] == k) return 1; h = (h + 1) & (HSZ - 1); }
    return 0;
}

/* ---------- wafir scanner ----------
 * Hemistich = F F C, F in {1101110 (mufaalatun), 1101010 (mufaaltun, 'asb)}, C = 11010 (fa'ulun). 4 variants x 19.
 * Emissions of a written letter (1 = moving letter, 0 = quiescent), arudi conventions, permissive:
 *   alif, word-initial : "1" (hamzat qat') or "" (hamzat wasl, dropped)
 *   alif, inside word  : "0" (mater / quiescent) or "1" (hamza seat)
 *   other letter, word-initial : "1"
 *   other letter, inside : "1", "0", "01" (unwritten shadda)
 *   any word-final letter : also "10" (tanwin, ishba'), and "0"/"1"
 */
static const char *PAT[4];
static char PATS[4][20];
static int ALIF1 = 1, SHADDA = 1;
static u128 BIT1, BIT0, BIT01, BIT10, START, DONE;
static u128 mk(const char *e) {
    u128 m = 0; int L = (int)strlen(e);
    for (int v = 0; v < 4; v++)
        for (int p = 0; p + L <= 19; p++)
            if (!strncmp(PATS[v] + p, e, L)) m |= ((u128)1) << (v * 20 + p);
    return m;
}
static void init_meter(void) {
    const char *F[2] = {"1101110", "1101010"};
    for (int a = 0; a < 2; a++) for (int b = 0; b < 2; b++) {
        int v = a * 2 + b; snprintf(PATS[v], 20, "%s%s%s", F[a], F[b], "11010");
    }
    BIT1 = mk("1"); BIT0 = mk("0"); BIT01 = mk("01"); BIT10 = mk("10");
    START = 0; DONE = 0;
    for (int v = 0; v < 4; v++) { START |= ((u128)1) << (v * 20); DONE |= ((u128)1) << (v * 20 + 19); }
}
/* advance a mask by one written letter */
static u128 step(u128 m, int letter, int first, int last) {
    u128 r = 0;
    if (letter == 0) {                       /* alif */
        if (first) { r |= (m & BIT1) << 1; r |= m; }
        else { r |= (m & BIT0) << 1; if (ALIF1) r |= (m & BIT1) << 1; }
        if (last && !first) r |= (m & BIT10) << 2;
        return r;
    }
    r |= (m & BIT1) << 1;
    if (!first) { r |= (m & BIT0) << 1; if (SHADDA) r |= (m & BIT01) << 2; }
    if (last) r |= (m & BIT10) << 2;
    return r;
}
#define MAXH 8
/* M = max complete hemistichs in one scanned run over the word sequence w (letters), words split by SP */
static int meter(const int *t, int n) {
    u128 mc[MAXH + 1]; memset(mc, 0, sizeof mc);
    int best = 0, i = 0;
    while (i < n) {
        if (t[i] == SP) { i++; continue; }
        int j = i; while (j < n && t[j] != SP) j++;
        mc[0] |= START;                       /* a scanned run may start at any word */
        for (int k = i; k < j; k++)
            for (int c = 0; c <= MAXH; c++) if (mc[c]) mc[c] = step(mc[c], t[k], k == i, k == j - 1);
        for (int c = MAXH - 1; c >= 0; c--) if (mc[c] & DONE) {
            mc[c] &= ~DONE; mc[c + 1] |= START; if (c + 1 > best) best = c + 1;
        }
        i = j;
    }
    return best;
}
static int scan_one(const int *t, int n) {   /* exactly one hemistich from start to end */
    u128 m = START; int i = 0;
    while (i < n) {
        if (t[i] == SP) { i++; continue; }
        int j = i; while (j < n && t[j] != SP) j++;
        for (int k = i; k < j; k++) m = step(m, t[k], k == i, k == j - 1);
        i = j;
    }
    return (m & DONE) != 0;
}

/* ---------- scoring ---------- */
static int key[MAXC];
static int buf[MAXS + MAXG + 8];
static double last_lm; static int last_att, last_M;
static int decode(int *out) {
    int n = 0;
    for (int g = 0; g < ng; g++) {
        for (int i = 0; i < glen[g]; i++) out[n++] = key[sg[gstart[g] + i]];
        out[n++] = SP;
    }
    return n;
}
static double score(void) {
    int n = decode(buf);
    double lm = 0; int a = SP, b = SP, c = SP;
    for (int i = 0; i < n; i++) { int d = buf[i]; lm += LM[((a * NS + b) * NS + c) * NS + d]; a = b; b = c; c = d; }
    int att = 0, k = 0;
    for (int g = 0; g < ng; g++) {
        int L = glen[g];
        if (L >= 2 && hget(wkey(buf + k, L))) att++;
        else if (L == 1) att += 0;
        k += L + 1;
    }
    int M = meter(buf, n);
    last_lm = lm; last_att = att; last_M = M;
    return lm + BETA * (2 * att - ng) + MU * M;
}

/* ---------- rng ---------- */
static uint64_t rs;
static uint64_t rnd(void) { rs ^= rs << 13; rs ^= rs >> 7; rs ^= rs << 17; return rs; }
static double urand(void) { return (rnd() >> 11) * (1.0 / 9007199254740992.0); }

static int load_ct(const char *path) {
    FILE *f = fopen(path, "r"); if (!f) { perror(path); exit(1); }
    char line[8192]; ns = ng = 0; nc = 0;
    while (fgets(line, sizeof line, f)) {
        if (line[0] == '#') continue;
        char *p = line; gstart[0] = 0; glen[0] = 0;
        while (*p) {
            while (*p == ' ' || *p == '\n') p++;
            if (!*p) break;
            if (*p == '|') { ng++; gstart[ng] = ns; glen[ng] = 0; p++; continue; }
            int v = (int)strtol(p, &p, 10);
            sg[ns++] = v; glen[ng]++; if (v + 1 > nc) nc = v + 1;
        }
        if (glen[ng]) ng++;
        break;
    }
    fclose(f); return 0;
}

int main(int argc, char **argv) {
    if (argc < 10) { fprintf(stderr, "usage\n"); return 1; }
    FILE *f = fopen(argv[2], "rb"); LM = malloc(sizeof(float) * NS * NS * NS * NS);
    if (!f || fread(LM, sizeof(float), NS * NS * NS * NS, f) != NS * NS * NS * NS) { fprintf(stderr, "lm\n"); return 1; }
    fclose(f);
    HT = calloc(HSZ, sizeof(uint64_t));
    f = fopen(argv[3], "r"); char line[4096]; int w[64];
    while (fgets(line, sizeof line, f)) { int n = 0; char *p = line; while (*p && *p != '\n') { w[n++] = (int)strtol(p, &p, 10); while (*p == ' ') p++; } if (n) hput(wkey(w, n)); }
    fclose(f);
    init_meter();
    if (getenv("ALIF1")) ALIF1 = atoi(getenv("ALIF1"));
    if (getenv("SHADDA")) SHADDA = atoi(getenv("SHADDA"));
    if (argc > 10 && !strcmp(argv[10], "scan")) {
        f = fopen(argv[1], "r");
        while (fgets(line, sizeof line, f)) {
            int t[512], n = 0; char *p = line;
            while (*p && *p != '\n') {
                while (*p == ' ') p++;
                if (*p == '|') { t[n++] = SP; p++; continue; }
                if (*p == '\n' || !*p) break;
                t[n++] = (int)strtol(p, &p, 10);
            }
            printf("%d %d\n", scan_one(t, n), meter(t, n));
        }
        return 0;
    }
    load_ct(argv[1]);
    if (argc > 10 && !strcmp(argv[10], "key")) {     /* score a given key (calibration): key letters in argv[11..] */
        BETA = atof(argv[7]); MU = atof(argv[8]);
        for (int c = 0; c < nc; c++) key[c] = atoi(argv[11 + c]);
        double s = score(); printf("K %.4f %.4f %d %d %d\n", s, last_lm, last_att, ng, last_M); return 0;
    }
    uint64_t seed = strtoull(argv[4], 0, 10);
    int R = atoi(argv[5]); long IT = atol(argv[6]);
    BETA = atof(argv[7]); MU = atof(argv[8]); MAXHOM = atoi(argv[9]);
    for (int r = 0; r < R; r++) {
        rs = seed * 1000003ULL + (uint64_t)r * 7919ULL + 88172645463325252ULL; for (int i = 0; i < 20; i++) rnd();
        int use[28]; memset(use, 0, sizeof use);
        for (int c = 0; c < nc; c++) { int l; do l = (int)(rnd() % 28); while (use[l] >= MAXHOM); key[c] = l; use[l]++; }
        double cur = score(), best = cur; int bkey[MAXC]; memcpy(bkey, key, sizeof key);
        double T0 = 3.0, T1 = 0.03;
        for (long it = 0; it < IT; it++) {
            double T = T0 * pow(T1 / T0, (double)it / IT);
            int c1 = (int)(rnd() % nc), old1 = key[c1], c2 = -1, old2 = -1;
            if (urand() < 0.3) { c2 = (int)(rnd() % nc); if (c2 == c1) continue; old2 = key[c2]; key[c1] = old2; key[c2] = old1; }
            else { int l = (int)(rnd() % 28); if (l == old1 || use[l] >= MAXHOM) continue; key[c1] = l; use[old1]--; use[l]++; }
            double s = score();
            if (s >= cur || urand() < exp((s - cur) / T)) { cur = s; if (s > best) { best = s; memcpy(bkey, key, sizeof key); } }
            else { if (c2 >= 0) { key[c1] = old1; key[c2] = old2; } else { use[key[c1]]--; use[old1]++; key[c1] = old1; } }
        }
        memcpy(key, bkey, sizeof key); double s = score();
        printf("R %d %.4f %.4f %d %d %d key:", r, s, last_lm, last_att, ng, last_M);
        for (int c = 0; c < nc; c++) printf(" %d", key[c]);
        printf("\n");
    }
    return 0;
}
