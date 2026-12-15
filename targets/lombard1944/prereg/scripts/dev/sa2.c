/* Lombard 1944, reprise 29/11/2026 : recuit simule sur K2 (2e passe d'une double transposition par colonnes).
   Score = bigrammes, trigrammes et quadrigrammes du texte intermediaire I presents parmi les suites a pas k1
   du clair d'ENTRAINEMENT (lettres '.' = tenues a part : toute suite qui en contient une est ignoree).
   '?' dans le chiffre = lettre perdue (jamais comptee).
   usage : sa2 CHIFFRE CLAIR_TRAIN k1 k2 iters restarts seed
   sortie : k1 k2 score ord[0..k2-1] (ordre de lecture des colonnes de la 2e grille) */
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <math.h>
#define WB 1
#define WT 3
#define WQ 6
static int n, np_, k1, k2; static char C[512], P[512];
static unsigned char B[26*26], T[26*26*26], Q[26*26*26*26];
static unsigned long long rs;
static unsigned rnd(void){ rs ^= rs<<13; rs ^= rs>>7; rs ^= rs<<17; return (unsigned)(rs>>11); }
static double urand(void){ return (rnd() % 1000000) / 1000000.0; }
static void decol(const char *in, int len, int k, const int *ord, char *out){
  int full = len/k, extra = len%k, start[128], p = 0, c, r;
  for (int i = 0; i < k; i++){ c = ord[i]; start[c] = p; p += full + (c < extra); }
  for (c = 0; c < k; c++){ int L = full + (c < extra); for (r = 0; r < L; r++) out[r*k+c] = in[start[c]+r]; }
}
static inline int ok(char ch){ return ch >= 'A' && ch <= 'Z'; }
static int score(const int *ord){
  char I[512]; decol(C, n, k2, ord, I); int s = 0;
  for (int x = 0; x + 1 < n; x++){
    if (!ok(I[x]) || !ok(I[x+1])) continue;
    int b = (I[x]-'A')*26 + (I[x+1]-'A'); s += WB*B[b];
    if (x + 2 < n && ok(I[x+2])){ int t = b*26 + (I[x+2]-'A'); s += WT*T[t];
      if (x + 3 < n && ok(I[x+3])) s += WQ*Q[t*26 + (I[x+3]-'A')]; }
  }
  return s;
}
static char Pp[512]; static int cl[128], cs[128];   /* clair complete a n lettres ; longueurs/debuts des colonnes du clair */
static int score1(const char *I, const int *o){
  int s = 0, pos = 0;
  for (int i = 0; i < k1; i++){ int j = o[i]; for (int r = 0; r < cl[j]; r++){ char a = Pp[r*k1 + j], b = I[pos + r]; if (a == b && ok(a)) s++; } pos += cl[j]; }
  return s;
}
static int solve_k1(const char *I, int *best_o){
  for (int i = 0; i < n; i++) Pp[i] = i < np_ ? P[i] : '.';
  int full = n/k1, extra = n%k1; for (int j = 0; j < k1; j++) cl[j] = full + (j < extra);
  int gb = -1;
  for (int R = 0; R < 8; R++){
    int o[128], c[128]; for (int i = 0; i < k1; i++) o[i] = i;
    for (int i = k1-1; i > 0; i--){ int j = rnd() % (i+1); int t = o[i]; o[i] = o[j]; o[j] = t; }
    int cur = score1(I, o);
    for (long it = 0; it < 200000; it++){
      double temp = 3.0 * (1.0 - it/200000.0) + 0.02;
      memcpy(c, o, sizeof(int)*k1); int a = rnd() % k1, b = rnd() % k1; if (a == b) continue;
      if (rnd() & 1){ int t = c[a]; c[a] = c[b]; c[b] = t; }
      else { if (a > b){ int t = a; a = b; b = t; } int t = c[a]; for (int i = a; i < b; i++) c[i] = c[i+1]; c[b] = t; }
      int sc = score1(I, c);
      if (sc >= cur || exp((sc - cur)/temp) > urand()){ cur = sc; memcpy(o, c, sizeof(int)*k1); }
      if (cur > gb){ gb = cur; memcpy(best_o, o, sizeof(int)*k1); }
    }
  }
  return gb;
}
int main(int argc, char **argv){
  if (argc < 8){ fprintf(stderr, "usage\n"); return 1; }
  strcpy(C, argv[1]); strcpy(P, argv[2]); n = strlen(C); np_ = strlen(P);
  k1 = atoi(argv[3]); k2 = atoi(argv[4]); long iters = atol(argv[5]); int restarts = atoi(argv[6]);
  rs = 0x9E3779B97F4A7C15ULL ^ (unsigned long long)atol(argv[7]) * 0xBF58476D1CE4E5B9ULL; if (!rs) rs = 1;
  for (int j = 0; j + k1 < np_; j++){
    if (!ok(P[j]) || !ok(P[j+k1])) continue;
    int b = (P[j]-'A')*26 + (P[j+k1]-'A'); B[b] = 1;
    if (j + 2*k1 < np_ && ok(P[j+2*k1])){ int t = b*26 + (P[j+2*k1]-'A'); T[t] = 1;
      if (j + 3*k1 < np_ && ok(P[j+3*k1])) Q[t*26 + (P[j+3*k1]-'A')] = 1; }
  }
  if (argc >= 9){ int o[128], i = 0; char *t = strtok(argv[8], ","); while (t){ o[i++] = atoi(t); t = strtok(NULL, ","); }
    printf("%d\n", score(o)); return 0; }   /* mode diagnostic : score d'un ordre donne */
  int gbest = -1, gord[128];
  for (int R = 0; R < restarts; R++){
    int ord[128], cand[128], bord[128];
    for (int i = 0; i < k2; i++) ord[i] = i;
    for (int i = k2-1; i > 0; i--){ int j = rnd() % (i+1); int t = ord[i]; ord[i] = ord[j]; ord[j] = t; }
    int cur = score(ord), best = cur; memcpy(bord, ord, sizeof(int)*k2);
    double T0 = getenv("T0") ? atof(getenv("T0")) : 12.0;
    for (long it = 0; it < iters; it++){
      double temp = T0 * (1.0 - (double)it/iters) + 0.05;
      memcpy(cand, ord, sizeof(int)*k2);
      int a = rnd() % k2, b = rnd() % k2, m = rnd() % 4; if (a == b) continue; if (a > b){ int t = a; a = b; b = t; }
      if (m == 0){ int t = cand[a]; cand[a] = cand[b]; cand[b] = t; }
      else if (m == 1){ for (int i = a, j = b; i < j; i++, j--){ int t = cand[i]; cand[i] = cand[j]; cand[j] = t; } }
      else if (m == 2){ int t = cand[a]; for (int i = a; i < b; i++) cand[i] = cand[i+1]; cand[b] = t; }
      else { int t = cand[b]; for (int i = b; i > a; i--) cand[i] = cand[i-1]; cand[a] = t; }
      int s = score(cand);
      if (s >= cur || exp((s - cur)/temp) > urand()){ cur = s; memcpy(ord, cand, sizeof(int)*k2);
        if (cur > best){ best = cur; memcpy(bord, ord, sizeof(int)*k2); } }
    }
    if (best > gbest){ gbest = best; memcpy(gord, bord, sizeof(int)*k2); }
  }
  char I[512]; decol(C, n, k2, gord, I); int o1[128]; int s1 = solve_k1(I, o1);
  int known = 0; for (int i = 0; i < n && i < np_; i++) if (ok(P[i])) known++;
  /* sortie : k1 k2 score2 accord1(positionnel, entrainement) | K2 | K1 */
  printf("%d %d %d %.3f |", k1, k2, gbest, (double)s1/known); for (int i = 0; i < k2; i++) printf(" %d", gord[i]);
  printf(" |"); for (int i = 0; i < k1; i++) printf(" %d", o1[i]); printf("\n");
  return 0;
}
