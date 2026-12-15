#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <stdint.h>

/*
 * Exhaustive 11! = 39,916,800 solver for the IJN Reciphered Dot Code (Blue Code)
 * July 1936 11x11 transposition grid (Rijneveld 2013, findpermutations.py).
 *
 * Uses exact mod-44 checksums x = (a + b + c - 1) mod 44 (with 0 -> 44).
 * Zero lexicon/frequency bias during search: pure mathematical checksum scoring.
 */

static const char *GRID_STR[11] = {
    "n x n x    ",
    " n n n n x ",
    "      x  xx",
    "x x    x   ",
    "  x   x    ",
    " x   x     ",
    "      x   x",
    "   xxx   x ",
    "x        x ",
    "x      x xx",
    " x    xxxxx"
};

static const char *ALPH[44] = {
    "A", "E", "Ha", "He", "Hi", "Ho", "Fu", "I", "Ka", "Ke", "Ki",
    "Ko", "Ku", "Ma", "Me", "Mi", "Mo", "Mu", "Na", "Ne", "Ni", "No",
    "O", "Ra", "Re", "Ri", "Ro", "Ru", "Sa", "Se", "Shi", "So", "Su",
    "Ta", "Te", "Chi", "To", "Tsu", "U", "Wa", "Wi", "Ya", "Yo", "Yu"
};

static int kana2int(const char *s) {
    if (strchr(s, '?') != NULL || strchr(s, '.') != NULL) return 0;
    for (int i = 0; i < 44; i++) {
        if (strcmp(s, ALPH[i]) == 0) return i + 1;
    }
    return -1;
}

typedef struct {
    int col[4];
    int row_idx[4]; /* index within column's active cells */
} GroupSpec;

static int col_len[11];
static int n_groups = 0;
static GroupSpec groups[25];
static int group_mask[25];

/* Precomputed: groups that become complete when column c is added given bitmask m */
/* Even simpler: in DFS over ciphertext column order, track col_start[c] and mask of placed cols */
static int tok[128];
static int tok_len = 0;
static int max_allowed_err = 0;
static int best_ok = -1;
static int best_tot = 0;

typedef struct {
    int ok;
    int tot;
    int perm[11];
} Solution;

#define MAX_SOLS 200
static Solution sols[MAX_SOLS];
static int n_sols = 0;

static int col_start[11];
static int cur_perm[11];
static int used_col[11];

/* For each group g, track which groups are active (only those whose 4 positions have no missing tok? No, tok depends on placement!) */
/* Precompute per-column list of groups containing that column */
static int col_groups[11][25];
static int col_ngroups[11];
static int active_group[25]; /* 1 if group is included in training score */

static inline int chk_valid(int a, int b, int c, int x) {
    int s = (a + b + c - 1) % 44;
    if (s <= 0) s += 44;
    return s == x;
}

static void dfs(int depth, int pos, int placed_mask, int ok_cnt, int eval_cnt, int err_cnt) {
    if (err_cnt > max_allowed_err) return;
    if (depth == 11) {
        if (ok_cnt > best_ok) {
            best_ok = ok_cnt;
            best_tot = eval_cnt;
            n_sols = 0;
        }
        if (ok_cnt == best_ok && n_sols < MAX_SOLS) {
            sols[n_sols].ok = ok_cnt;
            sols[n_sols].tot = eval_cnt;
            memcpy(sols[n_sols].perm, cur_perm, sizeof(cur_perm));
            n_sols++;
        }
        return;
    }
    for (int c = 0; c < 11; c++) {
        if (used_col[c]) continue;
        used_col[c] = 1;
        cur_perm[depth] = c;
        col_start[c] = pos;
        int nmask = placed_mask | (1 << c);
        int nok = ok_cnt;
        int neval = eval_cnt;
        int nerr = err_cnt;
        /* Check any active group containing c that is now fully placed */
        int ng = col_ngroups[c];
        for (int i = 0; i < ng; i++) {
            int g = col_groups[c][i];
            if (!active_group[g]) continue;
            if ((nmask & group_mask[g]) == group_mask[g] && (placed_mask & group_mask[g]) != group_mask[g]) {
                int v[4];
                int has_miss = 0;
                for (int k = 0; k < 4; k++) {
                    int cc = groups[g].col[k];
                    int rr = groups[g].row_idx[k];
                    v[k] = tok[col_start[cc] + rr];
                    if (v[k] == 0) has_miss = 1;
                }
                if (!has_miss) {
                    neval++;
                    if (chk_valid(v[0], v[1], v[2], v[3])) nok++;
                    else {
                        nerr++;
                        if (nerr > max_allowed_err) goto prune;
                    }
                }
            }
        }
        dfs(depth + 1, pos + col_len[c], nmask, nok, neval, nerr);
    prune:
        used_col[c] = 0;
    }
}

int main(int argc, char **argv) {
    if (argc < 3) {
        fprintf(stderr, "Usage: %s <telegram_file> <max_err> [offset=0] [block_len=90] [min_grp=0] [max_grp=99]\n", argv[0]);
        return 1;
    }
    const char *fname = argv[1];
    max_allowed_err = atoi(argv[2]);
    int offset = argc > 3 ? atoi(argv[3]) : 0;
    int req_len = argc > 4 ? atoi(argv[4]) : 90;
    int min_grp = argc > 5 ? atoi(argv[5]) : 0;
    int max_grp = argc > 6 ? atoi(argv[6]) : 99;

    FILE *fp = fopen(fname, "r");
    if (!fp) { perror("fopen"); return 1; }
    int all_tok[1024], all_n = 0;
    char buf[32];
    while (fscanf(fp, "%31s", buf) == 1 && all_n < 1024) {
        int v = kana2int(buf);
        if (v < 0) { fprintf(stderr, "Unknown token: %s\n", buf); return 1; }
        all_tok[all_n++] = v;
    }
    fclose(fp);

    int avail = all_n - offset;
    if (avail <= 0) { fprintf(stderr, "Offset past EOF\n"); return 1; }
    tok_len = avail < req_len ? avail : req_len;
    if (tok_len > 90) tok_len = 90;
    for (int i = 0; i < tok_len; i++) tok[i] = all_tok[offset + i];

    /* Build active cells & column lengths for tok_len */
    int active_r[90], active_c[90], active_is_plain[90];
    int col_pos_of_cell[11][11];
    memset(col_len, 0, sizeof(col_len));
    memset(col_pos_of_cell, -1, sizeof(col_pos_of_cell));

    int cnt = 0;
    int plain_r[90], plain_c[90], n_plain = 0;
    for (int r = 0; r < 11 && cnt < tok_len; r++) {
        for (int c = 0; c < 11 && cnt < tok_len; c++) {
            char ch = GRID_STR[r][c];
            if (ch == ' ' || ch == 'n') {
                active_r[cnt] = r;
                active_c[cnt] = c;
                active_is_plain[cnt] = (ch == ' ');
                col_pos_of_cell[r][c] = col_len[c]++;
                if (ch == ' ') {
                    plain_r[n_plain] = r;
                    plain_c[n_plain] = c;
                    n_plain++;
                }
                cnt++;
            }
        }
    }

    n_groups = n_plain / 4;
    memset(col_ngroups, 0, sizeof(col_ngroups));
    for (int g = 0; g < n_groups; g++) {
        int m = 0;
        for (int k = 0; k < 4; k++) {
            int r = plain_r[4*g + k];
            int c = plain_c[4*g + k];
            groups[g].col[k] = c;
            groups[g].row_idx[k] = col_pos_of_cell[r][c];
            m |= (1 << c);
        }
        group_mask[g] = m;
        active_group[g] = (g >= min_grp && g <= max_grp) ? 1 : 0;
        for (int c = 0; c < 11; c++) {
            if (m & (1 << c)) {
                col_groups[c][col_ngroups[c]++] = g;
            }
        }
    }

    int n_act = 0;
    for (int g = 0; g < n_groups; g++) if (active_group[g]) n_act++;
    printf("File=%s offset=%d len=%d plain=%d groups=%d active_groups=%d max_err=%d\n",
           fname, offset, tok_len, n_plain, n_groups, n_act, max_allowed_err);

    best_ok = -1;
    n_sols = 0;
    memset(used_col, 0, sizeof(used_col));
    dfs(0, 0, 0, 0, 0, 0);

    printf("Best score: %d / %d (solutions tied at best: %d)\n", best_ok, best_tot, n_sols);
    for (int s = 0; s < n_sols && s < 10; s++) {
        printf("  PERM[%d] (%d/%d): [", s, sols[s].ok, sols[s].tot);
        for (int i = 0; i < 11; i++) {
            printf("%d%s", sols[s].perm[i] + 1, i == 10 ? "]\n" : ",");
        }
    }
    return 0;
}
