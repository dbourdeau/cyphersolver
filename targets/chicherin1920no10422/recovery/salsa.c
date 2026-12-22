// salsa.c: simulated annealing for single ragged columnar transposition with explicit reception edits.
// One shared column order across one or more tapes (same SALAMBO key family); each tape has its own true
// length L (indicator suffix) and its own list of edit events that map the received stream onto L cells.
//   event (pos, delta, mob, lo, hi): delta>0 inserts delta masked cells before received position pos;
//   delta<0 deletes -delta received letters starting at pos. Sizes are fixed; SA moves positions only,
//   inside [lo, hi] (mob 1) or anywhere (mob 2); mob 0 never moves.
// Score: sum over all plaintext positions of LM[a][b][c][d] (lm/lm.bin, 27^4 float32; 26 = masked).
// Input (stdin):
//   W <w>
//   TAPE <name> <L> <received string with ? for masks>
//   EV <pos> <delta> <mob> <lo> <hi>        (zero or more, belonging to the last TAPE)
//   FIX <p0> ... <pW-1>                     (optional: fixed readout order, plain column per wire block)
//   INIT <p0> ... <pW-1>                    (optional: starting readout order)
// argv: lm.bin iters restarts seed T0 [outprefix]
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <math.h>

#define MAXT 8
#define MAXL 2400
#define MAXE 400
#define MAXW 64

static float *LM;
static int W, NT;
typedef struct { int pos, delta, mob, lo, hi; } Ev;
typedef struct {
  char name[64]; int L, n; unsigned char rec[MAXL];
  int ne; Ev ev[MAXE], best_ev[MAXE], save_ev[MAXE];
  unsigned char wire[MAXL], plain[MAXL];
} Tape;
static Tape T[MAXT];
static int fixed = 0, have_init = 0, initP[MAXW];

static unsigned long long rs;
static inline unsigned long long rnd(void) { rs ^= rs << 13; rs ^= rs >> 7; rs ^= rs << 17; return rs; }
static inline int ri(int n) { return (int)(rnd() % (unsigned long long)n); }
static inline double rf(void) { return (rnd() >> 11) * (1.0 / 9007199254740992.0); }

// build the L-cell wire from the received stream and events (events applied in position order)
static int build_wire(Tape *t) {
  // sort events by pos (insertion sort on a copy of indices)
  int idx[MAXE]; for (int i = 0; i < t->ne; i++) idx[i] = i;
  for (int i = 1; i < t->ne; i++) { int v = idx[i], j = i - 1;
    while (j >= 0 && t->ev[idx[j]].pos > t->ev[v].pos) { idx[j + 1] = idx[j]; j--; } idx[j + 1] = v; }
  int o = 0, r = 0, e = 0;
  while (o < t->L) {
    while (e < t->ne && t->ev[idx[e]].pos <= r) {
      Ev *v = &t->ev[idx[e]];
      if (v->delta > 0) { for (int k = 0; k < v->delta && o < t->L; k++) t->wire[o++] = 26; }
      else r += -v->delta;
      e++;
    }
    if (o >= t->L) break;
    if (r < t->n) t->wire[o++] = t->rec[r++]; else t->wire[o++] = 26;
  }
  return 0;
}

static double score_tape(Tape *t, const int *P) {
  build_wire(t);
  int rows = t->L / W, rem = t->L % W, off = 0;
  for (int k = 0; k < W; k++) {
    int c = P[k], len = rows + (c < rem);
    for (int r = 0; r < len; r++) t->plain[r * W + c] = t->wire[off + r];
    off += len;
  }
  double s = 0; int a = 26, b = 26, c = 26;
  const unsigned char *p = t->plain;
  for (int i = 0; i < t->L; i++) { int d = p[i]; s += LM[((a * 27 + b) * 27 + c) * 27 + d]; a = b; b = c; c = d; }
  return s;
}

static double score_all(const int *P) { double s = 0; for (int i = 0; i < NT; i++) s += score_tape(&T[i], P); return s; }

static void perm_move(int *P) {
  int m = ri(4);
  if (m == 0) { int i = ri(W), j = ri(W); int x = P[i]; P[i] = P[j]; P[j] = x; }
  else if (m == 1) { // move one element
    int i = ri(W), j = ri(W); if (i == j) return; int x = P[i];
    if (i < j) memmove(P + i, P + i + 1, (j - i) * sizeof(int)); else memmove(P + j + 1, P + j, (i - j) * sizeof(int));
    P[j] = x; }
  else if (m == 2) { // move a block
    int len = 1 + ri(W / 2), i = ri(W - len + 1), tmp[MAXW], rest[MAXW], nr = 0;
    memcpy(tmp, P + i, len * sizeof(int));
    for (int k = 0; k < W; k++) if (k < i || k >= i + len) rest[nr++] = P[k];
    int j = ri(nr + 1), o = 0;
    for (int k = 0; k < j; k++) P[o++] = rest[k];
    for (int k = 0; k < len; k++) P[o++] = tmp[k];
    for (int k = j; k < nr; k++) P[o++] = rest[k]; }
  else { int i = ri(W), j = ri(W); if (i > j) { int x = i; i = j; j = x; }
    while (i < j) { int x = P[i]; P[i] = P[j]; P[j] = x; i++; j--; } }
}

static int gap_move(void) { // returns tape index moved, -1 if none movable
  for (int tries = 0; tries < 20; tries++) {
    int ti = ri(NT); Tape *t = &T[ti]; if (!t->ne) continue;
    int e = ri(t->ne); Ev *v = &t->ev[e]; if (!v->mob) continue;
    memcpy(t->save_ev, t->ev, t->ne * sizeof(Ev));
    if (v->mob == 1 || rf() < 0.7) { int d = 1 + ri(6); if (ri(2)) d = -d; v->pos += d; }
    else v->pos = v->lo + ri(v->hi - v->lo + 1);
    if (v->pos < v->lo) v->pos = v->lo; if (v->pos > v->hi) v->pos = v->hi;
    return ti;
  }
  return -1;
}

int main(int argc, char **argv) {
  if (argc < 6) { fprintf(stderr, "usage: salsa lm.bin iters restarts seed T0 < job\n"); return 1; }
  FILE *f = fopen(argv[1], "rb"); LM = malloc(531441 * sizeof(float));
  if (fread(LM, sizeof(float), 531441, f) != 531441) return 2; fclose(f);
  long iters = atol(argv[2]); int restarts = atoi(argv[3]); rs = strtoull(argv[4], 0, 10) * 2654435761ULL + 88172645463325252ULL;
  double T0 = atof(argv[5]);
  char line[1 << 16], tok[64]; int fixP[MAXW];
  while (fgets(line, sizeof line, stdin)) {
    if (sscanf(line, "%63s", tok) != 1) continue;
    if (!strcmp(tok, "W")) sscanf(line, "%*s %d", &W);
    else if (!strcmp(tok, "TAPE")) { Tape *t = &T[NT++]; char buf[MAXL + 8];
      sscanf(line, "%*s %63s %d %2400s", t->name, &t->L, buf); t->n = strlen(buf);
      for (int i = 0; i < t->n; i++) t->rec[i] = (buf[i] >= 'A' && buf[i] <= 'Z') ? buf[i] - 'A' : 26; t->ne = 0; }
    else if (!strcmp(tok, "EV")) { Tape *t = &T[NT - 1]; Ev *v = &t->ev[t->ne++];
      sscanf(line, "%*s %d %d %d %d %d", &v->pos, &v->delta, &v->mob, &v->lo, &v->hi); }
    else if (!strcmp(tok, "FIX") || !strcmp(tok, "INIT")) { char *p = line + strlen(tok); int *dst = tok[0] == 'F' ? fixP : initP;
      for (int k = 0; k < W; k++) dst[k] = (int)strtol(p, &p, 10);
      if (tok[0] == 'F') fixed = 1; else have_init = 1; }
  }
  int P[MAXW], bestP[MAXW]; double best = -1e18; double tot_scored = 0;
  for (int i = 0; i < NT; i++) tot_scored += T[i].L;
  for (int rr = 0; rr < restarts; rr++) {
    if (fixed) memcpy(P, fixP, W * sizeof(int));
    else if (have_init && rr == 0) memcpy(P, initP, W * sizeof(int));
    else { for (int k = 0; k < W; k++) P[k] = k; for (int k = W - 1; k > 0; k--) { int j = ri(k + 1), x = P[k]; P[k] = P[j]; P[j] = x; } }
    // randomize free events
    for (int i = 0; i < NT; i++) for (int e = 0; e < T[i].ne; e++) { Ev *v = &T[i].ev[e];
      if (v->mob == 2 && !(have_init && rr == 0)) v->pos = v->lo + ri(v->hi - v->lo + 1); }
    double cur = score_all(P), rbest = cur; int rP[MAXW]; memcpy(rP, P, W * sizeof(int));
    Ev rev[MAXT][MAXE]; for (int i = 0; i < NT; i++) memcpy(rev[i], T[i].ev, T[i].ne * sizeof(Ev));
    int has_ev = 0; for (int i = 0; i < NT; i++) for (int e = 0; e < T[i].ne; e++) if (T[i].ev[e].mob) has_ev = 1;
    for (long it = 0; it < iters; it++) {
      double temp = T0 * (1.0 - (double)it / iters) + 1e-3;
      int newP[MAXW]; memcpy(newP, P, W * sizeof(int)); int ti = -1;
      if (!fixed && (!has_ev || rf() < 0.75)) perm_move(newP);
      else { ti = gap_move(); if (ti < 0) continue; }
      double s = score_all(newP);
      if (s >= cur || rf() < exp((s - cur) / temp)) {
        cur = s; memcpy(P, newP, W * sizeof(int));
        if (cur > rbest) { rbest = cur; memcpy(rP, P, W * sizeof(int)); for (int i = 0; i < NT; i++) memcpy(rev[i], T[i].ev, T[i].ne * sizeof(Ev)); }
      } else if (ti >= 0) memcpy(T[ti].ev, T[ti].save_ev, T[ti].ne * sizeof(Ev));
    }
    // restart result
    for (int i = 0; i < NT; i++) memcpy(T[i].ev, rev[i], T[i].ne * sizeof(Ev));
    printf("RESTART %d %.4f", rr, rbest / tot_scored); for (int k = 0; k < W; k++) printf(" %d", rP[k]); printf("\n");
    if (rbest > best) { best = rbest; memcpy(bestP, rP, W * sizeof(int)); for (int i = 0; i < NT; i++) memcpy(T[i].best_ev, rev[i], T[i].ne * sizeof(Ev)); }
  }
  for (int i = 0; i < NT; i++) memcpy(T[i].ev, T[i].best_ev, T[i].ne * sizeof(Ev));
  score_all(bestP);
  printf("BEST %.4f W %d ORDER", best / tot_scored, W); for (int k = 0; k < W; k++) printf(" %d", bestP[k]); printf("\n");
  for (int i = 0; i < NT; i++) { Tape *t = &T[i];
    printf("EVENTS %s", t->name); for (int e = 0; e < t->ne; e++) printf(" %d:%d", t->ev[e].pos, t->ev[e].delta); printf("\n");
    printf("PLAIN %s ", t->name); for (int k = 0; k < t->L; k++) putchar(t->plain[k] == 26 ? '?' : 'A' + t->plain[k]); printf("\n"); }
  return 0;
}
