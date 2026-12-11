/*
 * solve_bazin1573.c
 *
 * Ciphertext-only homophonic simulated-annealing solver for Jean Bazin's
 * 15 September 1573 Cracow dispatches (BnF Cinq cents de Colbert 338,
 * pp. 189-198; Gallica ark:/12148/btv1b10033937d).
 *
 * Uses a 22-letter 16th-century French alphabet (j->i, v->u, no k/w) scored by
 * joint character 5-gram log-probabilities regularised by L1 empirical unigram
 * divergence and per-letter homophone caps, preventing collapse onto 'e' or
 * greedy null overuse.
 *
 * Compile:
 *   cc -O3 -Wall -Wextra -Werror -o solve_bazin1573 solve_bazin1573.c -lm
 * Usage:
 *   ./solve_bazin1573 <fr16_corpus.txt> <transcription.txt> [restarts] [steps]
 */

#define _POSIX_C_SOURCE 200809L
#include <math.h>
#include <stdint.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <sys/types.h>

#define ALPHA 22
static const char LETTERS[ALPHA + 1] = "abcdefghilmnopqrstuxyz";

#define N4 (ALPHA * ALPHA * ALPHA * ALPHA)
#define N5 (N4 * ALPHA)

static float *logp5 = NULL;
static double target_freq[ALPHA];

static int char_to_idx(unsigned char uc) {
    if (uc == 0) return -1;
    char c = (char)uc;
    if (c >= 'A' && c <= 'Z') c = (char)(c - 'A' + 'a');
    if (c == 'j') c = 'i';
    if (c == 'v') c = 'u';
    const char *p = strchr(LETTERS, c);
    return (p != NULL && *p != '\0') ? (int)(p - LETTERS) : -1;
}

static int is_vowel_idx(int c) {
    char ch = LETTERS[c];
    return (ch == 'a' || ch == 'e' || ch == 'i' || ch == 'o' || ch == 'u' || ch == 'y');
}

static void build_lm(const char *corpus_path) {
    FILE *f = fopen(corpus_path, "rb");
    if (!f) {
        perror("fopen(corpus)");
        exit(1);
    }
    if (fseek(f, 0, SEEK_END) != 0) {
        perror("fseek");
        fclose(f);
        exit(1);
    }
    long sz = ftell(f);
    if (sz < 0) {
        perror("ftell");
        fclose(f);
        exit(1);
    }
    rewind(f);

    unsigned char *buf = malloc((size_t)sz + 1);
    if (!buf) {
        fprintf(stderr, "Out of memory allocating corpus buffer\n");
        fclose(f);
        exit(1);
    }
    size_t rd = fread(buf, 1, (size_t)sz, f);
    fclose(f);

    uint32_t *cnt5 = calloc((size_t)N5, sizeof(uint32_t));
    if (!cnt5) {
        fprintf(stderr, "Out of memory allocating 5-gram table\n");
        free(buf);
        exit(1);
    }

    uint64_t uni[ALPHA] = {0};
    uint64_t total_uni = 0, total_5 = 0;
    int w[5] = {-1, -1, -1, -1, -1};
    int fill = 0;

    for (size_t i = 0; i < rd; i++) {
        int c = char_to_idx(buf[i]);
        if (c < 0) continue;
        uni[c]++;
        total_uni++;
        if (fill < 5) {
            w[fill++] = c;
            if (fill < 5) continue;
        } else {
            w[0] = w[1];
            w[1] = w[2];
            w[2] = w[3];
            w[3] = w[4];
            w[4] = c;
        }
        int idx5 = (((w[0] * ALPHA + w[1]) * ALPHA + w[2]) * ALPHA + w[3]) * ALPHA + w[4];
        cnt5[idx5]++;
        total_5++;
    }
    free(buf);

    if (total_uni == 0 || total_5 == 0) {
        fprintf(stderr, "Corpus contained insufficient alphabetic text\n");
        free(cnt5);
        exit(1);
    }

    for (int a = 0; a < ALPHA; a++) {
        target_freq[a] = (double)uni[a] / (double)total_uni;
    }

    logp5 = malloc((size_t)N5 * sizeof(float));
    if (!logp5) {
        fprintf(stderr, "Out of memory allocating logp5\n");
        free(cnt5);
        exit(1);
    }
    const double smooth = 0.2;
    const double denom = (double)total_5 + (double)N5 * smooth;
    for (int idx5 = 0; idx5 < N5; idx5++) {
        logp5[idx5] = (float)log(((double)cnt5[idx5] + smooth) / denom);
    }
    free(cnt5);
}

#define NVALS (ALPHA + 1)
#define VAL_NULL ALPHA
#define MAX_SYMS 64
#define SYM_NAME_CAP 32
#define MAX_STREAM 32768

static char sym_names[MAX_SYMS][SYM_NAME_CAP];
static int sym_counts[MAX_SYMS];
static int n_syms = 0;
static int stream[MAX_STREAM];
static int n_stream = 0;

static int get_sym(const char *s) {
    if (strlen(s) >= SYM_NAME_CAP) {
        fprintf(stderr, "Cipher symbol name exceeds %d bytes: %s\n", SYM_NAME_CAP - 1, s);
        exit(1);
    }
    for (int i = 0; i < n_syms; i++) {
        if (strcmp(sym_names[i], s) == 0) return i;
    }
    if (n_syms >= MAX_SYMS) {
        fprintf(stderr, "Too many distinct cipher symbols (> %d)\n", MAX_SYMS);
        exit(1);
    }
    snprintf(sym_names[n_syms], sizeof(sym_names[0]), "%s", s);
    return n_syms++;
}

static uint64_t rng_state = 88172645463325252ULL;
static inline uint64_t xorshift64(void) {
    uint64_t x = rng_state;
    x ^= x << 13;
    x ^= x >> 7;
    x ^= x << 17;
    return rng_state = x;
}

static double score_key(const int *key, int max_null_syms) {
    int n_null_syms = 0;
    int null_tokens = 0;
    int cap[ALPHA] = {0};
    int out_uni[ALPHA] = {0};
    int total_out = 0;

    for (int s = 0; s < n_syms; s++) {
        int kv = key[s];
        if (kv == VAL_NULL) {
            n_null_syms++;
            null_tokens += sym_counts[s];
        } else {
            cap[kv]++;
            int lim = (is_vowel_idx(kv) || LETTERS[kv] == 's') ? 5 : 4;
            if (cap[kv] > lim) return -1e9;
            out_uni[kv] += sym_counts[s];
            total_out += sym_counts[s];
        }
    }
    if (n_null_syms > max_null_syms || null_tokens * 5 > (total_out + null_tokens) || total_out < 200) {
        return -1e9;
    }

    int distinct = 0;
    for (int a = 0; a < ALPHA; a++) {
        if (cap[a] > 0) distinct++;
    }
    if (distinct < 17) return -1e9;

    double sum = 0.0;
    int n_scored = 0;
    int w0 = -1, w1 = -1, w2 = -1, w3 = -1;
    int fill = 0;

    for (int i = 0; i < n_stream; i++) {
        int tok = stream[i];
        if (tok < 0) {
            fill = 0;
            continue;
        }
        int c = key[tok];
        if (c == VAL_NULL) continue;
        if (fill < 4) {
            if (fill == 0) w0 = c;
            else if (fill == 1) w1 = c;
            else if (fill == 2) w2 = c;
            else w3 = c;
            fill++;
        } else {
            int idx4 = ((w0 * ALPHA + w1) * ALPHA + w2) * ALPHA + w3;
            sum += logp5[idx4 * ALPHA + c];
            n_scored++;
            w0 = w1;
            w1 = w2;
            w2 = w3;
            w3 = c;
        }
    }
    if (n_scored < 150) return -1e9;

    double l1 = 0.0;
    for (int a = 0; a < ALPHA; a++) {
        l1 += fabs(((double)out_uni[a] / (double)total_out) - target_freq[a]);
    }
    return (sum / (double)n_scored) - 1.8 * l1;
}

static void load_cipher(const char *cipher_path) {
    FILE *f = fopen(cipher_path, "r");
    if (!f) {
        perror("fopen(cipher)");
        exit(1);
    }
    char *line = NULL;
    size_t cap = 0;
    ssize_t len;
    while ((len = getline(&line, &cap, f)) != -1) {
        if (len == 0 || line[0] == '#' || line[0] == '\n' || line[0] == '\r') continue;
        char *p = line;
        /* Skip line label (e.g. p191.10) */
        while (*p && *p != ' ' && *p != '\t') p++;
        while (*p) {
            while (*p == ' ' || *p == '\t' || *p == '\r' || *p == '\n') p++;
            if (!*p) break;
            if (*p == '{') {
                while (*p && *p != '}') p++;
                if (*p == '}') p++;
                if (n_stream >= MAX_STREAM) {
                    fprintf(stderr, "Stream exceeds MAX_STREAM (%d)\n", MAX_STREAM);
                    free(line);
                    fclose(f);
                    exit(1);
                }
                stream[n_stream++] = -1;
                continue;
            }
            if (*p == '<') {
                while (*p && *p != '>') p++;
                if (*p == '>') p++;
                if (n_stream >= MAX_STREAM) {
                    fprintf(stderr, "Stream exceeds MAX_STREAM (%d)\n", MAX_STREAM);
                    free(line);
                    fclose(f);
                    exit(1);
                }
                stream[n_stream++] = -1;
                continue;
            }
            char tok[SYM_NAME_CAP + 4];
            size_t k = 0;
            while (*p && *p != ' ' && *p != '\t' && *p != '\r' && *p != '\n') {
                if (k + 1 >= sizeof(tok)) {
                    fprintf(stderr, "Cipher token exceeds maximum length (%d)\n", SYM_NAME_CAP - 1);
                    free(line);
                    fclose(f);
                    exit(1);
                }
                tok[k++] = *p++;
            }
            tok[k] = '\0';
            if (strcmp(tok, "?") == 0) {
                if (n_stream >= MAX_STREAM) {
                    fprintf(stderr, "Stream exceeds MAX_STREAM (%d)\n", MAX_STREAM);
                    free(line);
                    fclose(f);
                    exit(1);
                }
                stream[n_stream++] = -1;
            } else {
                int s = get_sym(tok);
                sym_counts[s]++;
                if (n_stream >= MAX_STREAM) {
                    fprintf(stderr, "Stream exceeds MAX_STREAM (%d)\n", MAX_STREAM);
                    free(line);
                    fclose(f);
                    exit(1);
                }
                stream[n_stream++] = s;
            }
        }
    }
    free(line);
    fclose(f);
}

int main(int argc, char **argv) {
    if (argc < 3) {
        fprintf(stderr, "Usage: %s <fr16_corpus.txt> <transcription.txt> [restarts] [steps]\n", argv[0]);
        return 1;
    }
    int restarts = (argc > 3) ? atoi(argv[3]) : 32;
    int steps = (argc > 4) ? atoi(argv[4]) : 150000;
    if (restarts <= 0 || steps <= 0) {
        fprintf(stderr, "Invalid restarts or steps\n");
        return 1;
    }

    build_lm(argv[1]);
    load_cipher(argv[2]);
    if (n_syms < 17 || n_stream < 200) {
        fprintf(stderr, "Ciphertext too short or too few distinct symbols (%d items, %d symbols)\n", n_stream, n_syms);
        free(logp5);
        return 1;
    }
    printf("Loaded %d stream items across %d distinct cipher symbols\n", n_stream, n_syms);

    int best_global_key[MAX_SYMS] = {0};
    double best_global = -1e9;
    const int max_null_syms = 4;

    for (int r = 0; r < restarts; r++) {
        rng_state = 123456789ULL + (uint64_t)r * 987654321ULL;
        int key[MAX_SYMS];
        int pool[] = {0, 4, 8, 12, 18, 15, 16, 17, 11, 9, 3, 2, 10, 13, 1, 5, 6, 7};
        for (int s = 0; s < n_syms; s++) {
            if (s < ALPHA) key[s] = s;
            else key[s] = pool[(s - ALPHA) % 18];
        }
        for (int i = n_syms - 1; i > 0; i--) {
            int j = (int)(xorshift64() % (uint64_t)(i + 1));
            int tmp = key[i];
            key[i] = key[j];
            key[j] = tmp;
        }

        double cur = score_key(key, max_null_syms);
        double best_r = cur;
        int best_r_key[MAX_SYMS];
        memcpy(best_r_key, key, sizeof(key));

        for (int st = 0; st < steps; st++) {
            double t = 0.06 * pow(0.0005 / 0.06, (double)st / (double)steps);
            double u = (double)(xorshift64() & 0xFFFFFF) / (double)0x1000000;
            int s1 = -1, s2 = -1, old1 = -1, old2 = -1;

            if (u < 0.55) {
                s1 = (int)(xorshift64() % (uint64_t)n_syms);
                old1 = key[s1];
                int nv = (int)(xorshift64() % NVALS);
                if (nv == old1) continue;
                key[s1] = nv;
            } else {
                s1 = (int)(xorshift64() % (uint64_t)n_syms);
                s2 = (int)(xorshift64() % (uint64_t)n_syms);
                if (s1 == s2 || key[s1] == key[s2]) continue;
                old1 = key[s1];
                old2 = key[s2];
                key[s1] = old2;
                key[s2] = old1;
            }

            double sc = score_key(key, max_null_syms);
            double diff = sc - cur;
            double acc = (double)(xorshift64() & 0xFFFFFF) / (double)0x1000000;
            if (diff >= 0.0 || (sc > -1e8 && exp(diff / t) > acc)) {
                cur = sc;
                if (cur > best_r) {
                    best_r = cur;
                    memcpy(best_r_key, key, sizeof(key));
                }
            } else {
                key[s1] = old1;
                if (s2 >= 0) key[s2] = old2;
            }
        }

        if (best_r > best_global) {
            best_global = best_r;
            memcpy(best_global_key, best_r_key, sizeof(best_global_key));
            printf("[restart %2d] best=%.5f\n", r, best_global);
            fflush(stdout);
        }
    }

    if (best_global <= -1e8) {
        fprintf(stderr, "No valid key candidate satisfied length/homophone constraints\n");
        free(logp5);
        return 1;
    }

    printf("\n=== RECOVERED KEY (score=%.5f) ===\n", best_global);
    for (int s = 0; s < n_syms; s++) {
        int kv = best_global_key[s];
        char ch_buf[2] = {0, 0};
        const char *val = "NULL";
        if (kv != VAL_NULL) {
            ch_buf[0] = LETTERS[kv];
            val = ch_buf;
        }
        printf("%s\t%s\t%d\n", sym_names[s], val, sym_counts[s]);
    }
    free(logp5);
    return 0;
}
