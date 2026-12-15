/* Lombard 1944, reprise 29/11/2026 : attaque a clair connu d'une double transposition par colonnes.
   Etape 1 (K2) : recherche en faisceau, colonne de la 2e grille par colonne, de gauche a droite.
     Colonne c = segment contigu du chiffre [s, s+L_c) (L_c connu : longue si c < n % k2).
     Les lignes de la 2e grille sont les lignes du texte intermediaire I ; deux lettres voisines d'une ligne sont
     (le plus souvent) des lettres du clair a distance k1. Increment par ligne = poids W[l] de la plus longue
     chaine a pas k1 du clair d'ENTRAINEMENT qui finit sur la lettre posee ('.' = lettre tenue a part, jamais egale).
     Largeur BBIG (30000) pour les colonnes 0-2, puis B ; au plus CAP (40) enfants par parent ; segments disjoints
     avec controle de pavage (lacunes remplissables). Etats finals : 3 meilleurs x rotations des colonnes compatibles.
   Etape 2 (K1) : recuit sur un score par segments tolerant une insertion/suppression du clair tape, puis recuit
     court et montee sur la plus longue sous-suite commune (bande +-10) entre dec(I,K1) et le clair d'entrainement.
   usage : beam CHIFFRE CLAIR_TRAIN k1 k2 B seed [debuts_vrais : calibration seulement]
   sortie : k1 k2 score_faisceau accord_segments accord_LCS | K2 (ordre de lecture) | K1 (ordre de lecture)
   accord_LCS = LCS / nombre de lettres d'entrainement : c'est le critere de candidature (>= 0,85). */
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <math.h>
#define WB 1
#define WT 3
#define WQ 6
#define MAXN 512
#define MAXK 128
#define MAXCH 9   /* longueur maximale de chaine comptee */
static const int W[MAXCH+1] = {0, 0, 1, 3, 6, 10, 15, 21, 28, 36};   /* poids selon la longueur de chaine a pas k1 */
static int pos[26][MAXN], npos[26];
static int n, np_, k1, k2, F2, X2; static char C[MAXN], P[MAXN];
static unsigned char Bs[26*26], Ts[26*26*26], Qs[26*26*26*26];
static unsigned long long rs;
static unsigned rnd(void){ rs ^= rs<<13; rs ^= rs>>7; rs ^= rs<<17; return (unsigned)(rs>>11); }
static double urand(void){ return (rnd() % 1000000) / 1000000.0; }
static inline int ok(char ch){ return ch >= 'A' && ch <= 'Z'; }
typedef struct { int sc; short st[MAXK]; unsigned long long used[8]; } State;
typedef struct { int sc; int idx; short s; } Cand;
static int L(int c){ return F2 + (c < X2); }
static int isused(const State *S, int a, int b){ for (int i = a; i < b; i++) if (S->used[i>>6] >> (i&63) & 1) return 1; return 0; }
static int cmpc(const void *a, const void *b){ return ((const Cand*)b)->sc - ((const Cand*)a)->sc; }
/* une lacune de longueur g peut-elle etre remplie par t segments de longueur F2 ou F2+1 ? */
static int tmin(int g){ return (g + F2) / (F2 + 1); }   /* ceil(g/(F2+1)) */
static int tmax(int g){ return g / F2; }
static int fillable(int g){ if (g == 0) return 1; for (int t = 1; t * F2 <= g; t++) if (g <= t * (F2 + 1)) return 1; return 0; }
static int gap_ok(const State *S, int a, int b){
  int l = a; while (l > 0 && !(S->used[(l-1)>>6] >> ((l-1)&63) & 1)) l--;
  int r = b; while (r < n && !(S->used[r>>6] >> (r&63) & 1)) r++;
  return fillable(a - l) && fillable(r - b);
}
static char Pp[MAXN]; static int cl[MAXK];
/* score de K1 : lettres egales entre chaque segment de I et la colonne du clair qu'il porte ; tolere UNE
   insertion/suppression du clair tape par segment (apres la ligne z, la colonne voisine j-1 ou j+1 prend le relais). */
static inline int eqp(int idx, char b){ return idx >= 0 && idx < n && Pp[idx] == b && ok(b); }
static int score1(const char *I, const int *o){
  int s = 0, pos = 0;
  for (int i = 0; i < k1; i++){
    int j = o[i], Lj = cl[j], tot0 = 0, totm = 0, totp = 0, best;
    for (int r = 0; r < Lj; r++){ char b = I[pos + r]; tot0 += eqp(r*k1 + j, b); totm += eqp(r*k1 + j - 1, b); totp += eqp(r*k1 + j + 1, b); }
    best = tot0; int pre = 0, sm = totm, sp = totp;
    for (int z = 0; z < Lj; z++){   /* lignes < z : colonne j ; lignes >= z : colonne j-1 ou j+1 */
      if (pre + sm > best) best = pre + sm; if (pre + sp > best) best = pre + sp;
      char b = I[pos + z]; pre += eqp(z*k1 + j, b); sm -= eqp(z*k1 + j - 1, b); sp -= eqp(z*k1 + j + 1, b);
    }
    s += best; pos += Lj;
  }
  return s;
}
/* score fin de K1 : plus longue sous-suite commune (bande +-BW) entre dec(I,K1) et le clair d'entrainement */
#define BW 10
static int lcs_score(const char *I, const int *o){
  char O[MAXN]; int pos = 0;
  for (int i = 0; i < k1; i++){ int j = o[i]; for (int r = 0; r < cl[j]; r++) O[r*k1 + j] = I[pos + r]; pos += cl[j]; }
  static int prev[MAXN + 2*BW + 2], cur_[MAXN + 2*BW + 2];
  int m = np_;
  for (int jj = 0; jj <= m; jj++) prev[jj] = 0;
  for (int i = 1; i <= n; i++){
    int lo = i - BW < 1 ? 1 : i - BW, hi = i + BW > m ? m : i + BW;
    cur_[lo-1] = (lo-1 >= i-BW-1 && lo - 1 >= 0) ? prev[lo-1] : 0; if (lo - 1 < i - BW) cur_[lo-1] = 0;
    for (int jj = lo; jj <= hi; jj++){
      int a = prev[jj-1] + (O[i-1] == P[jj-1] && ok(P[jj-1]));
      int b = prev[jj] , c = cur_[jj-1];
      if (jj > i - 1 + BW) b = 0;
      int v = a > b ? a : b; cur_[jj] = v > c ? v : c;
    }
    for (int jj = hi + 1; jj <= m && jj <= hi + 1; jj++) cur_[jj] = cur_[hi];
    for (int jj = (lo-1 > 0 ? lo-1 : 0); jj <= (hi+1 < m ? hi+1 : m); jj++) prev[jj] = cur_[jj];
  }
  return prev[m < n + BW ? m : n + BW];
}
static int polish_k1(const char *I, int *o){
  /* recuit court sur le score LCS, puis montee exhaustive */
  { int cur0 = lcs_score(I, o), best0 = cur0, c[MAXK], b0[MAXK]; memcpy(b0, o, sizeof(int)*k1);
    for (long it = 0; it < 40000; it++){
      double temp = 2.0 * (1.0 - it/40000.0) + 0.02;
      memcpy(c, o, sizeof(int)*k1); int a = rnd() % k1, b = rnd() % k1; if (a == b) continue;
      if (rnd() & 1){ int t = c[a]; c[a] = c[b]; c[b] = t; }
      else { if (a > b){ int t = a; a = b; b = t; } int t = c[a]; for (int i = a; i < b; i++) c[i] = c[i+1]; c[b] = t; }
      int sc = lcs_score(I, c);
      if (sc >= cur0 || exp((sc - cur0)/temp) > urand()){ cur0 = sc; memcpy(o, c, sizeof(int)*k1); }
      if (cur0 > best0){ best0 = cur0; memcpy(b0, o, sizeof(int)*k1); }
    }
    memcpy(o, b0, sizeof(int)*k1); }
  int cur = lcs_score(I, o), improved = 1;
  while (improved){ improved = 0;
    for (int a = 0; a < k1; a++) for (int b = 0; b < k1; b++){ if (a == b) continue;
      int c[MAXK]; memcpy(c, o, sizeof(int)*k1);
      if (a < b){ int t = c[a]; for (int i = a; i < b; i++) c[i] = c[i+1]; c[b] = t; }
      else { int t = c[a]; c[a] = c[b]; c[b] = t; }
      int sc = lcs_score(I, c); if (sc > cur){ cur = sc; memcpy(o, c, sizeof(int)*k1); improved = 1; } }
  }
  return cur;
}
static int solve_k1r(const char *I, int *best_o, int restarts);
static int solve_k1(const char *I, int *best_o){ return solve_k1r(I, best_o, 8); }
static int solve_k1r(const char *I, int *best_o, int restarts){
  for (int i = 0; i < n; i++) Pp[i] = i < np_ ? P[i] : '.';
  int full = n/k1, extra = n%k1; for (int j = 0; j < k1; j++) cl[j] = full + (j < extra);
  int gb = -1;
  for (int R = 0; R < restarts; R++){
    int o[MAXK], c[MAXK]; for (int i = 0; i < k1; i++) o[i] = i;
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
  if (argc < 7){ fprintf(stderr, "usage\n"); return 1; }
  strcpy(C, argv[1]); strcpy(P, argv[2]); n = strlen(C); np_ = strlen(P);
  k1 = atoi(argv[3]); k2 = atoi(argv[4]); int B = atoi(argv[5]);
  int BBIG = getenv("BBIG") ? atoi(getenv("BBIG")) : 30000;   /* largeur pour les colonnes 0-2 (peu d'information) */
  int CAP = getenv("CAP") ? atoi(getenv("CAP")) : 40;         /* enfants max par parent (diversite) */
  rs = 0x9E3779B97F4A7C15ULL ^ (unsigned long long)atol(argv[6]) * 0xBF58476D1CE4E5B9ULL; if (!rs) rs = 1;
  F2 = n / k2; X2 = n % k2;
  for (int j = 0; j + k1 < np_; j++){
    if (!ok(P[j]) || !ok(P[j+k1])) continue;
    int b = (P[j]-'A')*26 + (P[j+k1]-'A'); Bs[b] = 1;
    if (j + 2*k1 < np_ && ok(P[j+2*k1])){ int t = b*26 + (P[j+2*k1]-'A'); Ts[t] = 1;
      if (j + 3*k1 < np_ && ok(P[j+3*k1])) Qs[t*26 + (P[j+3*k1]-'A')] = 1; }
  }
  for (int j = 0; j < np_; j++) if (ok(P[j])) pos[P[j]-'A'][npos[P[j]-'A']++] = j;
  int BM = B > BBIG ? B : BBIG;
  State *cur = calloc(BM, sizeof(State)), *nxt = calloc(BM, sizeof(State));
  Cand *cd = malloc(sizeof(Cand) * (size_t)BM * MAXN); int *kids = calloc(BM, sizeof(int));
  int ncur = 1; memset(&cur[0], 0, sizeof(State));
  int truest[MAXK], havetrue = 0;   /* diagnostic (calibration seulement) : debuts vrais "s0,s1,..." */
  if (argc >= 8){ char *t = strtok(argv[7], ","); while (t){ truest[havetrue++] = atoi(t); t = strtok(NULL, ","); } }
  for (int c = 0; c < k2; c++){
    int Lc = L(c), nc = 0;
    for (int si = 0; si < ncur; si++){
      State *S = &cur[si];
      /* lacunes de l'etat : bornes et sommes des nombres min/max de segments */
      int gl[MAXN], gr[MAXN], smin = 0, smax = 0, Rafter = k2 - c - 1;
      for (int p = 0; p < n; ){
        if (S->used[p>>6] >> (p&63) & 1){ p++; continue; }
        int q = p; while (q < n && !(S->used[q>>6] >> (q&63) & 1)) q++;
        for (int z = p; z < q; z++){ gl[z] = p; gr[z] = q; }
        smin += tmin(q - p); smax += tmax(q - p); p = q;
      }
      for (int s = 0; s + Lc <= n; s++){
        if (isused(S, s, s + Lc)) continue;
        { int l = gl[s], r = gr[s], g = r - l, a = s - l, b = r - s - Lc;
          if (!fillable(a) || !fillable(b)) continue;
          int mn = smin - tmin(g) + tmin(a) + tmin(b), mx = smax - tmax(g) + tmax(a) + tmax(b);
          if (Rafter < mn || Rafter > mx) continue; }
        int inc = 0;
        if (c >= 1) for (int r = 0; r < Lc; r++){
          char x0 = C[s + r]; if (!ok(x0)) continue;
          int bestl = 1, mmax = c < MAXCH-1 ? c : MAXCH-1;
          for (int u = 0; u < npos[x0-'A']; u++){
            int q = pos[x0-'A'][u], l = 1;
            for (int m = 1; m <= mmax; m++){ int p = q - m*k1; if (p < 0) break; char xm = C[S->st[c-m] + r]; if (xm != P[p]) break; l++; }
            if (l > bestl) bestl = l;
          }
          inc += W[bestl];
        }
        if (havetrue && s == truest[c]){ int m = 1; for (int q = 0; q < c; q++) if (S->st[q] != truest[q]){ m = 0; break; } if (m) fprintf(stderr, "  c=%d candidat vrai genere sc=%d inc=%d\n", c, S->sc + inc, inc); }
        cd[nc].sc = S->sc + inc; cd[nc].idx = si; cd[nc].s = s; nc++;
      }
    }
    if (nc == 0){ printf("%d %d -1 0 | |\n", k1, k2); return 0; }
    qsort(cd, nc, sizeof(Cand), cmpc);
    int Bc = c <= 2 ? BBIG : B, nn = 0;
    memset(kids, 0, sizeof(int) * ncur);
    for (int i = 0; i < nc && nn < Bc; i++){
      if (c >= 2 && kids[cd[i].idx] >= CAP) continue;
      kids[cd[i].idx]++;
      nxt[nn] = cur[cd[i].idx]; nxt[nn].st[c] = cd[i].s; nxt[nn].sc = cd[i].sc;
      for (int p = cd[i].s; p < cd[i].s + Lc; p++) nxt[nn].used[p>>6] |= 1ULL << (p&63);
      nn++;
    }
    State *t = cur; cur = nxt; nxt = t; ncur = nn;
    if (havetrue){ int rk = -1; for (int i = 0; i < ncur && rk < 0; i++){ int m = 1; for (int q = 0; q <= c; q++) if (cur[i].st[q] != truest[q]){ m = 0; break; } if (m) rk = i; }
      fprintf(stderr, "c=%d rang_vrai=%d best=%d\n", c, rk, cur[0].sc); if (rk < 0) havetrue = 0; }
  }
  /* Etats finals : les TOPF meilleurs, et pour chacun toutes les rotations des colonnes compatibles avec les
     longueurs (le score par chaines est presque invariant par decalage des colonnes). Choix final = meilleur
     accord positionnel apres K1 (lettres d'entrainement seulement). */
  int lcsfin = 0;
  int TOPF = ncur < 3 ? ncur : 3, bestst[MAXK], bests1 = -1, bestsc = 0, o1[MAXK], bo1[MAXK];
  for (int f = 0; f < TOPF; f++){
    State *S = &cur[f];
    for (int t = 0; t < k2; t++){
      int st2[MAXK], okr = 1;
      for (int c = 0; c < k2; c++){ int src = (c + t) % k2; if (L(src) != L(c)){ okr = 0; break; } st2[c] = S->st[src]; }
      if (!okr) continue;
      char I[MAXN]; for (int c = 0; c < k2; c++) for (int r = 0; r < L(c); r++) I[r*k2 + c] = C[st2[c] + r];
      int s1 = solve_k1r(I, o1, 1);
      if (s1 > bests1){ bests1 = s1; bestsc = S->sc; memcpy(bestst, st2, sizeof(int)*k2); memcpy(bo1, o1, sizeof(int)*k1); }
    }
  }
  { char I[MAXN]; for (int c = 0; c < k2; c++) for (int r = 0; r < L(c); r++) I[r*k2 + c] = C[bestst[c] + r];
    int s1 = solve_k1r(I, o1, 8); if (s1 > bests1){ bests1 = s1; memcpy(bo1, o1, sizeof(int)*k1); }
    lcsfin = polish_k1(I, bo1); }
  int ord[MAXK]; for (int i = 0; i < k2; i++) ord[i] = i;
  for (int i = 0; i < k2; i++) for (int j = i+1; j < k2; j++) if (bestst[ord[j]] < bestst[ord[i]]){ int t = ord[i]; ord[i] = ord[j]; ord[j] = t; }
  int known = 0; for (int i = 0; i < n && i < np_; i++) if (ok(P[i])) known++;
  printf("%d %d %d %.3f %.3f |", k1, k2, bestsc, (double)bests1/known, (double)lcsfin/known); for (int i = 0; i < k2; i++) printf(" %d", ord[i]);
  printf(" |"); for (int i = 0; i < k1; i++) printf(" %d", bo1[i]); printf("\n");
  return 0;
}
