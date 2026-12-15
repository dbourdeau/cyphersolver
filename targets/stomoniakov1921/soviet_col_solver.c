// soviet_col_solver.c - Multi-threaded C solver for 1921 Soviet transposition ciphers
// Supports:
//   mode 0: standard columnar (write rows L->R, read cols top->down in key order)
//   mode 1: mirror-row columnar (write rows R->L, read cols top->down in key order)
//   mode 2: boustrophedon output (alternating col read down/up by key rank)
//   mode 3: snake input (write even rows L->R, odd rows R->L; read cols top->down)
//   mode 4: inverted columnar (write cols in key order, read rows L->R)
//   mode 5: same-key double columnar (pt -> E_key -> E_key -> ct)
//   mode 6: bottom-up columnar (write rows L->R, read all cols bottom->up in key order)
// Compile: clang -O3 -march=native -pthread soviet_col_solver.c -o soviet_col_solver -lm

#include <ctype.h>
#include <math.h>
#include <pthread.h>
#include <stdint.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>

#define MAX_LEN 2048
#define MAX_W 128

static float LLR1[32];
static float LLR2[32 * 32];
static float LLR3[32 * 32 * 32];
static float LLR4[32 * 32 * 32 * 32];
static float *LLR5 = NULL; // 32^5 = 33,554,432 floats (128 MB)

static int load_llr(const char *path) {
    FILE *f = fopen(path, "rb");
    if (!f) { perror("fopen llr"); return -1; }
    float t1[26];
    if (fread(t1, sizeof(float), 26, f) != 26) return -1;
    for (int a = 0; a < 26; a++) LLR1[a] = t1[a];

    float *t2 = malloc(26 * 26 * sizeof(float));
    if (fread(t2, sizeof(float), 26 * 26, f) != 26 * 26) return -1;
    for (int a = 0; a < 26; a++)
        for (int b = 0; b < 26; b++)
            LLR2[(a << 5) | b] = t2[a * 26 + b];
    free(t2);

    size_t n3 = 26 * 26 * 26;
    float *t3 = malloc(n3 * sizeof(float));
    if (fread(t3, sizeof(float), n3, f) != n3) return -1;
    size_t idx = 0;
    for (int a = 0; a < 26; a++)
        for (int b = 0; b < 26; b++)
            for (int c = 0; c < 26; c++)
                LLR3[(a << 10) | (b << 5) | c] = t3[idx++];
    free(t3);

    size_t n4 = 26ULL * 26 * 26 * 26;
    float *t4 = malloc(n4 * sizeof(float));
    if (fread(t4, sizeof(float), n4, f) != n4) return -1;
    idx = 0;
    for (int a = 0; a < 26; a++)
        for (int b = 0; b < 26; b++)
            for (int c = 0; c < 26; c++)
                for (int d = 0; d < 26; d++)
                    LLR4[(a << 15) | (b << 10) | (c << 5) | d] = t4[idx++];
    free(t4);

    size_t n5 = 26ULL * 26 * 26 * 26 * 26;
    float *t5 = malloc(n5 * sizeof(float));
    if (fread(t5, sizeof(float), n5, f) != n5) return -1;
    LLR5 = calloc(1ULL << 25, sizeof(float));
    idx = 0;
    for (uint32_t a = 0; a < 26; a++)
        for (uint32_t b = 0; b < 26; b++)
            for (uint32_t c = 0; c < 26; c++)
                for (uint32_t d = 0; d < 26; d++)
                    for (uint32_t e = 0; e < 26; e++)
                        LLR5[(a << 20) | (b << 15) | (c << 10) | (d << 5) | e] = t5[idx++];
    free(t5);
    fclose(f);
    return 0;
}

static inline uint64_t xorshift64(uint64_t *s) {
    uint64_t x = *s;
    x ^= x << 13;
    x ^= x >> 7;
    x ^= x << 17;
    *s = x;
    return x;
}
static inline double rand01(uint64_t *s) {
    return (xorshift64(s) >> 11) * (1.0 / 9007199254740992.0);
}
static inline int rand_int(uint64_t *s, int n) {
    return (int)(xorshift64(s) % (uint64_t)n);
}

// Build mapping p[0..n-1] such that plain[i] = ct[p[i]]
static inline void build_map(int n, int w, const int *order, int mode, int *p) {
    int h = n / w;
    int r = n % w;
    int lens[MAX_W];
    int st[MAX_W];

    if (mode == 4) {
        // Inverted columnar: plaintext written down columns in `order`, ct read row-by-row L->R!
        // In grid of width w, cell (row, col) exists iff row*w + col < n, i.e., col < r ? row <= h : row < h.
        // Wait: ct is read row-by-row, so cell (row, col) is at ct[row * w + col]!
        // Plaintext fills column order[0], then order[1], ...
        int pos = 0;
        for (int k = 0; k < w; k++) {
            int col = order[k];
            int L = h + (col < r ? 1 : 0);
            for (int row = 0; row < L; row++) {
                p[pos++] = row * w + col;
            }
        }
        return;
    }

    for (int c = 0; c < w; c++) lens[c] = h + (c < r ? 1 : 0);
    int cur = 0;
    int rank[MAX_W];
    for (int k = 0; k < w; k++) {
        int c = order[k];
        st[c] = cur;
        rank[c] = k;
        cur += lens[c];
    }

    if (mode == 5) {
        // Same-key double columnar: plain1[i] = ct[m1[i]], plain[i] = plain1[m1[i]] = ct[m1[m1[i]]]
        int m1[MAX_LEN];
        for (int i = 0; i < n; i++) {
            int row = i / w, col = i % w;
            m1[i] = st[col] + row;
        }
        for (int i = 0; i < n; i++) p[i] = m1[m1[i]];
        return;
    }

    for (int i = 0; i < n; i++) {
        int row = i / w;
        int rem = i % w;
        int col = rem;
        if (mode == 1) {
            // Mirror row R->L: on the last incomplete row (row == h, only rem < r exists),
            // if clerk wrote R->L from right edge, columns w-1 .. w-r would be long instead of 0..r-1!
            // Wait: if we reverse column numbering (col = w - 1 - rem), then columns w-r..w-1 have length h+1:
            // let's recompute lens/st for right-justified incomplete row!
            col = rem; // handled below
        } else if (mode == 3) {
            // Snake input: even rows L->R, odd rows R->L!
            // Note: on last incomplete row (row == h), if odd, does it start from right? Usually only full rows snake, or last row starts R->L if odd.
            if ((row & 1) && (row < h)) col = w - 1 - rem;
        }
        if (mode == 2 && (rank[col] & 1)) {
            p[i] = st[col] + lens[col] - 1 - row;
        } else if (mode == 6) {
            p[i] = st[col] + lens[col] - 1 - row;
        } else {
            p[i] = st[col] + row;
        }
    }

    if (mode == 1) {
        // Right-to-left rows: columns w-1, w-2, ..., w-r have length h+1!
        for (int c = 0; c < w; c++) lens[c] = h + (c >= w - r ? 1 : 0);
        cur = 0;
        for (int k = 0; k < w; k++) {
            int c = order[k];
            st[c] = cur;
            cur += lens[c];
        }
        for (int i = 0; i < n; i++) {
            int row = i / w;
            int col = w - 1 - (i % w);
            p[i] = st[col] + row;
        }
    }
}

// Fast L2-cache-resident order-4 evaluator for inner SA loop (4 MB table = zero DRAM stalls!)
static inline double eval_seq4(const int8_t *ct, int n, int w, const int *order, int mode) {
    int p[MAX_LEN];
    build_map(n, w, order, mode, p);
    double sum = 0.0;
    int known = 0;
    int clen = 0;
    uint32_t ctx = 0;
    for (int i = 0; i < n; i++) {
        int v = ct[p[i]];
        if (v < 0) {
            clen = 0;
            ctx = 0;
        } else {
            ctx = ((ctx << 5) | (uint32_t)v) & 0xFFFFFU;
            clen++;
            if (clen == 1) sum += LLR1[v];
            else if (clen == 2) sum += LLR2[ctx & 0x3FFU];
            else if (clen == 3) sum += LLR3[ctx & 0x7FFFU];
            else sum += LLR4[ctx];
            known++;
        }
    }
    return known > 0 ? (sum / (double)known) : -99.0;
}

static inline double eval_seq(const int8_t *ct, int n, int w, const int *order, int mode) {
    int p[MAX_LEN];
    build_map(n, w, order, mode, p);
    double sum = 0.0;
    int known = 0;
    int clen = 0;
    uint32_t ctx = 0;
    for (int i = 0; i < n; i++) {
        int v = ct[p[i]];
        if (v < 0) {
            clen = 0;
            ctx = 0;
        } else {
            ctx = ((ctx << 5) | (uint32_t)v) & 0x1FFFFFFU;
            clen++;
            if (clen == 1) sum += LLR1[v];
            else if (clen == 2) sum += LLR2[ctx & 0x3FFU];
            else if (clen == 3) sum += LLR3[ctx & 0x7FFFU];
            else if (clen == 4) sum += LLR4[ctx & 0xFFFFFU];
            else sum += LLR5[ctx];
            known++;
        }
    }
    return known > 0 ? (sum / (double)known) : -99.0;
}

static void order_to_rank(const int *o, int *r, int w) {
    for (int i = 0; i < w; i++) r[o[i]] = i;
}
static void rank_to_order(const int *r, int *o, int w) {
    for (int c = 0; c < w; c++) o[r[c]] = c;
}

static void apply_move(int *arr, int w, uint64_t *rng) {
    double m = rand01(rng);
    if (m < 0.45) {
        int a = rand_int(rng, w);
        int b = rand_int(rng, w - 1);
        if (b >= a) b++;
        int tmp = arr[a]; arr[a] = arr[b]; arr[b] = tmp;
    } else if (m < 0.85) {
        int maxl = w / 2;
        if (maxl < 1) maxl = 1;
        int l = 1 + rand_int(rng, maxl);
        int a = rand_int(rng, w - l + 1);
        int b = rand_int(rng, w - l + 1);
        if (a == b) return;
        int tmp[MAX_W];
        memcpy(tmp, arr + a, l * sizeof(int));
        if (b < a) {
            memmove(arr + b + l, arr + b, (a - b) * sizeof(int));
        } else {
            memmove(arr + a, arr + a + l, (b - a) * sizeof(int));
        }
        memcpy(arr + b, tmp, l * sizeof(int));
    } else {
        int maxl = w / 2;
        if (maxl < 2) maxl = 2;
        int l = 2 + rand_int(rng, maxl - 1);
        if (l > w) l = w;
        int a = rand_int(rng, w - l + 1);
        for (int i = 0; i < l / 2; i++) {
            int tmp = arr[a + i];
            arr[a + i] = arr[a + l - 1 - i];
            arr[a + l - 1 - i] = tmp;
        }
    }
}

static double greedy_polish4(const int8_t *ct, int n, int w, int *order, int mode) {
    double cur = eval_seq4(ct, n, w, order, mode);
    int improved = 1;
    int guard = 0;
    while (improved && guard++ < 5) {
        improved = 0;
        for (int space = 0; space < 2; space++) {
            int s[MAX_W], cand[MAX_W], trial_o[MAX_W];
            if (space == 0) order_to_rank(order, s, w);
            else memcpy(s, order, w * sizeof(int));

            for (int a = 0; a < w; a++) {
                for (int b = a + 1; b < w; b++) {
                    memcpy(cand, s, w * sizeof(int));
                    int tmp = cand[a]; cand[a] = cand[b]; cand[b] = tmp;
                    if (space == 0) rank_to_order(cand, trial_o, w);
                    else memcpy(trial_o, cand, w * sizeof(int));
                    double sc = eval_seq4(ct, n, w, trial_o, mode);
                    if (sc > cur + 1e-6) {
                        cur = sc;
                        memcpy(s, cand, w * sizeof(int));
                        improved = 1;
                    }
                }
            }
            int max_l = 3;
            int win_b = (w <= 24) ? w : 8;
            for (int l = 1; l <= max_l && l < w; l++) {
                for (int a = 0; a <= w - l; a++) {
                    int blk[MAX_W];
                    memcpy(blk, s + a, l * sizeof(int));
                    int rem[MAX_W];
                    memcpy(rem, s, a * sizeof(int));
                    memcpy(rem + a, s + a + l, (w - a - l) * sizeof(int));
                    int b0 = (a - win_b > 0) ? (a - win_b) : 0;
                    int b1 = (a + win_b < w - l) ? (a + win_b) : (w - l);
                    for (int b = b0; b <= b1; b++) {
                        if (b == a) continue;
                        memcpy(cand, rem, b * sizeof(int));
                        memcpy(cand + b, blk, l * sizeof(int));
                        memcpy(cand + b + l, rem + b, (w - l - b) * sizeof(int));
                        if (space == 0) rank_to_order(cand, trial_o, w);
                        else memcpy(trial_o, cand, w * sizeof(int));
                        double sc = eval_seq4(ct, n, w, trial_o, mode);
                        if (sc > cur + 1e-6) {
                            cur = sc;
                            memcpy(s, cand, w * sizeof(int));
                            improved = 1;
                            goto next_len4;
                        }
                    }
                }
                next_len4:;
            }
            if (space == 0) rank_to_order(s, order, w);
            else memcpy(order, s, w * sizeof(int));
        }
    }
    return eval_seq(ct, n, w, order, mode);
}

static double solve_one(const int8_t *ct, int n, int w, int mode, int iters, int restarts, uint64_t seed_base, int *best_out) {
    double global_best = -999.0;
    for (int rs = 0; rs < restarts; rs++) {
        uint64_t rng = 1099511628211ULL * (seed_base * 131ULL + (uint64_t)rs + 1ULL) + 987654321ULL;
        int o[MAX_W];
        for (int i = 0; i < w; i++) o[i] = i;
        for (int i = w - 1; i > 0; i--) {
            int j = rand_int(&rng, i + 1);
            int tmp = o[i]; o[i] = o[j]; o[j] = tmp;
        }
        double cur = eval_seq4(ct, n, w, o, mode);
        double loc_best = cur;
        int loc_o[MAX_W];
        memcpy(loc_o, o, w * sizeof(int));

        double t0 = 0.12, t1 = 0.001;
        for (int it = 0; it < iters; it++) {
            double frac = (double)it / (double)iters;
            double temp = t0 * pow(t1 / t0, frac);
            int cand_o[MAX_W];
            if (rand01(&rng) < 0.5) {
                memcpy(cand_o, o, w * sizeof(int));
                apply_move(cand_o, w, &rng);
            } else {
                int rnk[MAX_W];
                order_to_rank(o, rnk, w);
                apply_move(rnk, w, &rng);
                rank_to_order(rnk, cand_o, w);
            }
            double sc = eval_seq4(ct, n, w, cand_o, mode);
            double d = sc - cur;
            if (d >= 0.0 || rand01(&rng) < exp(d / temp)) {
                cur = sc;
                memcpy(o, cand_o, w * sizeof(int));
                if (cur > loc_best) {
                    loc_best = cur;
                    memcpy(loc_o, o, w * sizeof(int));
                }
            }
        }
        if (loc_best > global_best) {
            global_best = loc_best;
            memcpy(best_out, loc_o, w * sizeof(int));
        }
    }
    global_best = greedy_polish4(ct, n, w, best_out, mode);
    return global_best;
}

typedef struct {
    int w;
    int pre;
    int tail;
    int mode;
    double real_sc;
    double ctrl_sc;
    double delta;
    int best_order[MAX_W];
    char preview[160];
} Job;

static Job *JOBS = NULL;
static int N_JOBS = 0;
static int NEXT_JOB = 0;
static pthread_mutex_t JOB_LOCK = PTHREAD_MUTEX_INITIALIZER;

static int8_t BASE_CT[MAX_LEN];
static int8_t BASE_CTRL[MAX_LEN];
static int BASE_LEN = 0;
static int G_ITERS = 60000;
static int G_RESTARTS = 6;
static int G_CTRL_RESTARTS = 3;

static void decode_str(const int8_t *ct, int n, int w, const int *order, int mode, char *out, int max_out) {
    int p[MAX_LEN];
    build_map(n, w, order, mode, p);
    int lim = n < max_out - 1 ? n : max_out - 1;
    for (int i = 0; i < lim; i++) {
        int v = ct[p[i]];
        out[i] = (v < 0) ? '?' : (char)('a' + v);
    }
    out[lim] = '\0';
}

static double CTRL_CACHE[8][MAX_W][256];
static int CTRL_DONE[8][MAX_W][256];
static pthread_mutex_t CTRL_LOCK = PTHREAD_MUTEX_INITIALIZER;

static void *worker_fn(void *arg) {
    (void)arg;
    while (1) {
        pthread_mutex_lock(&JOB_LOCK);
        int jid = NEXT_JOB++;
        pthread_mutex_unlock(&JOB_LOCK);
        if (jid >= N_JOBS) break;

        Job *jb = &JOBS[jid];
        int n = jb->pre + BASE_LEN + jb->tail;
        if (n >= MAX_LEN || jb->w >= n) {
            jb->real_sc = -99.0; jb->ctrl_sc = -99.0; jb->delta = -99.0;
            continue;
        }
        int8_t ct[MAX_LEN];
        for (int i = 0; i < jb->pre; i++) ct[i] = -1;
        memcpy(ct + jb->pre, BASE_CT, BASE_LEN);
        for (int i = 0; i < jb->tail; i++) ct[jb->pre + BASE_LEN + i] = -1;

        jb->real_sc = solve_one(ct, n, jb->w, jb->mode, G_ITERS, G_RESTARTS, (uint64_t)(jid * 17 + 1), jb->best_order);

        int bucket = (jb->pre + jb->tail) / 8;
        if (bucket > 255) bucket = 255;
        pthread_mutex_lock(&CTRL_LOCK);
        int have_c = CTRL_DONE[jb->mode][jb->w][bucket];
        double cval = CTRL_CACHE[jb->mode][jb->w][bucket];
        pthread_mutex_unlock(&CTRL_LOCK);

        if (!have_c) {
            int8_t ctrl[MAX_LEN];
            for (int i = 0; i < jb->pre; i++) ctrl[i] = -1;
            memcpy(ctrl + jb->pre, BASE_CTRL, BASE_LEN);
            for (int i = 0; i < jb->tail; i++) ctrl[jb->pre + BASE_LEN + i] = -1;
            int ctrl_o[MAX_W];
            cval = solve_one(ctrl, n, jb->w, jb->mode, G_ITERS, G_CTRL_RESTARTS, (uint64_t)(jb->w * 997 + bucket + 9999), ctrl_o);
            pthread_mutex_lock(&CTRL_LOCK);
            CTRL_CACHE[jb->mode][jb->w][bucket] = cval;
            CTRL_DONE[jb->mode][jb->w][bucket] = 1;
            pthread_mutex_unlock(&CTRL_LOCK);
        }
        jb->ctrl_sc = cval;
        jb->delta = jb->real_sc - jb->ctrl_sc;
        decode_str(ct, n, jb->w, jb->best_order, jb->mode, jb->preview, sizeof(jb->preview));
    }
    return NULL;
}

static int cmp_jobs(const void *a, const void *b) {
    const Job *ja = (const Job *)a;
    const Job *jb = (const Job *)b;
    if (jb->delta > ja->delta) return 1;
    if (jb->delta < ja->delta) return -1;
    return 0;
}

int main(int argc, char **argv) {
    if (argc < 11) {
        fprintf(stderr, "Usage: %s <llr.bin> <msg.txt> <wmin> <wmax> <pre_min> <pre_max> <pre_step> <tail_min> <tail_max> <tail_step> [modes_mask=1] [iters=60000] [restarts=6] [threads=10]\n", argv[0]);
        return 1;
    }
    if (load_llr(argv[1]) != 0) return 1;

    FILE *fm = fopen(argv[2], "r");
    if (!fm) { perror("msg"); return 1; }
    int ch;
    BASE_LEN = 0;
    while ((ch = fgetc(fm)) != EOF && BASE_LEN < MAX_LEN) {
        if (isalpha(ch)) BASE_CT[BASE_LEN++] = (int8_t)(tolower(ch) - 'a');
        else if (ch == '?') BASE_CT[BASE_LEN++] = -1;
    }
    fclose(fm);

    // Build shuffled control preserving exact '?' positions!
    int8_t known_pool[MAX_LEN];
    int nk = 0;
    for (int i = 0; i < BASE_LEN; i++) if (BASE_CT[i] >= 0) known_pool[nk++] = BASE_CT[i];
    uint64_t srng = 7777777ULL;
    for (int i = nk - 1; i > 0; i--) {
        int j = rand_int(&srng, i + 1);
        int8_t t = known_pool[i]; known_pool[i] = known_pool[j]; known_pool[j] = t;
    }
    int kp = 0;
    for (int i = 0; i < BASE_LEN; i++) {
        BASE_CTRL[i] = (BASE_CT[i] < 0) ? -1 : known_pool[kp++];
    }

    int wmin = atoi(argv[3]), wmax = atoi(argv[4]);
    int pre_min = atoi(argv[5]), pre_max = atoi(argv[6]), pre_step = atoi(argv[7]);
    int tail_min = atoi(argv[8]), tail_max = atoi(argv[9]), tail_step = atoi(argv[10]);
    int modes_mask = (argc > 11) ? atoi(argv[11]) : 1;
    G_ITERS = (argc > 12) ? atoi(argv[12]) : 60000;
    G_RESTARTS = (argc > 13) ? atoi(argv[13]) : 6;
    int n_threads = (argc > 14) ? atoi(argv[14]) : 10;
    G_CTRL_RESTARTS = G_RESTARTS >= 4 ? (G_RESTARTS / 2) : 2;

    if (pre_step < 1) pre_step = 1;
    if (tail_step < 1) tail_step = 1;

    int cap = 200000;
    JOBS = calloc(cap, sizeof(Job));
    for (int m = 0; m < 7; m++) {
        if (!(modes_mask & (1 << m))) continue;
        for (int w = wmin; w <= wmax; w++) {
            for (int pre = pre_min; pre <= pre_max; pre += pre_step) {
                for (int tail = tail_min; tail <= tail_max; tail += tail_step) {
                    if (N_JOBS >= cap) break;
                    JOBS[N_JOBS].w = w;
                    JOBS[N_JOBS].pre = pre;
                    JOBS[N_JOBS].tail = tail;
                    JOBS[N_JOBS].mode = m;
                    N_JOBS++;
                }
            }
        }
    }

    printf("Loaded %s (len=%d, known=%d). Running %d jobs across %d threads (iters=%d, restarts=%d)...\n",
           argv[2], BASE_LEN, nk, N_JOBS, n_threads, G_ITERS, G_RESTARTS);
    fflush(stdout);

    pthread_t th[32];
    if (n_threads > 32) n_threads = 32;
    for (int t = 0; t < n_threads; t++) pthread_create(&th[t], NULL, worker_fn, NULL);
    for (int t = 0; t < n_threads; t++) pthread_join(th[t], NULL);

    qsort(JOBS, N_JOBS, sizeof(Job), cmp_jobs);
    int show_n = N_JOBS < 25 ? N_JOBS : 25;
    printf("\n=== TOP %d RESULTS (sorted by delta = real - ctrl) ===\n", show_n);
    for (int i = 0; i < show_n; i++) {
        Job *jb = &JOBS[i];
        printf("#%02d mode=%d W=%2d pre=%3d tail=%3d | real=%+.4f ctrl=%+.4f DELTA=%+.4f | %.95s\n",
               i + 1, jb->mode, jb->w, jb->pre, jb->tail, jb->real_sc, jb->ctrl_sc, jb->delta, jb->preview);
    }

    // Print full grid and key of #1
    if (N_JOBS > 0) {
        Job *b = &JOBS[0];
        int n = b->pre + BASE_LEN + b->tail;
        int8_t ct[MAX_LEN];
        for (int i = 0; i < b->pre; i++) ct[i] = -1;
        memcpy(ct + b->pre, BASE_CT, BASE_LEN);
        for (int i = 0; i < b->tail; i++) ct[b->pre + BASE_LEN + i] = -1;
        char full[MAX_LEN + 4];
        decode_str(ct, n, b->w, b->best_order, b->mode, full, sizeof(full));
        printf("\n=== BEST #1 FULL DECODE (mode=%d W=%d pre=%d tail=%d real=%+.4f ctrl=%+.4f delta=%+.4f) ===\n",
               b->mode, b->w, b->pre, b->tail, b->real_sc, b->ctrl_sc, b->delta);
        printf("ORDER: [");
        for (int k = 0; k < b->w; k++) printf("%d%s", b->best_order[k], k + 1 < b->w ? ", " : "]\n");
        for (int i = 0; i < n; i += b->w) {
            printf("  %.*s\n", (n - i < b->w) ? (n - i) : b->w, full + i);
        }
    }
    free(JOBS);
    free(LLR5);
    return 0;
}
