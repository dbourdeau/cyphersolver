/* enigma_neighbours.c - how often does real Enigma I output show alphabet-neighbour pairs?
 * Simulates M messages on Enigma I, UKW B (random wheel order from I-V, rings, start, 10 plugs),
 * enciphers a given plaintext (use '?' for a random letter) and counts, per message:
 *   d1  = neighbouring letters differing by +-1 in the alphabet (cyclic),
 *   d12 = differing by 1 or 2 (doubles excluded), d012 = same with doubles included,
 * and how often an enciphered 3-letter indicator is three ascending consecutive letters (like RST).
 * Build: gcc -O2 -o enigma_neighbours enigma_neighbours.c
 * Run:   ./enigma_neighbours 1000000 '????...' (97 characters)
 *
 * MIT License. Copyright (c) 2026 Krzysztof Atlasiewicz.
 * Permission is hereby granted, free of charge, to any person obtaining a copy of this software
 * and associated documentation files (the "Software"), to deal in the Software without restriction,
 * including without limitation the rights to use, copy, modify, merge, publish, distribute,
 * sublicense, and/or sell copies of the Software, and to permit persons to whom the Software is
 * furnished to do so, subject to the following conditions: The above copyright notice and this
 * permission notice shall be included in all copies or substantial portions of the Software.
 * THE SOFTWARE IS PROVIDED "AS IS", WITHOUT WARRANTY OF ANY KIND, EXPRESS OR IMPLIED.
 */
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
static const char *W[5] = {"EKMFLGDQVZNTOWYHXUSPAIBRCJ", "AJDKSIRUXBLHWTMCQGZNPYFVOE",
                           "BDFHJLCPRTXVZNYEIWGAKMUSQO", "ESOVPZJAYQUIRHXLNFTGKDCMWB",
                           "VZBRGITYUPSDNHLXAWMJQOFECK"};
static const int NOTCH[5] = {16, 4, 21, 9, 25}; /* Q E V J Z */
static const char *UKWB = "YRUHQSLDPXNGOKMIEBFZCWVJAT";
static int fw[5][26], bw[5][26], uk[26];
static unsigned long long s = 88172645463325252ULL;
static unsigned rnd(void) { s ^= s << 13; s ^= s >> 7; s ^= s << 17; return (unsigned)(s >> 11); }

static int enc(const int *o, const int *ring, int *pos, const int *pb, int c) {
    int l = pos[0], m = pos[1], r = pos[2];
    if (m == NOTCH[o[1]]) { m = (m + 1) % 26; l = (l + 1) % 26; }   /* double step */
    else if (r == NOTCH[o[2]]) m = (m + 1) % 26;
    r = (r + 1) % 26; pos[0] = l; pos[1] = m; pos[2] = r;
    int x = pb[c];
    for (int i = 2; i >= 0; i--) { int off = (pos[i] - ring[i] + 26) % 26; x = (fw[o[i]][(x + off) % 26] - off + 26) % 26; }
    x = uk[x];
    for (int i = 0; i < 3; i++) { int off = (pos[i] - ring[i] + 26) % 26; x = (bw[o[i]][(x + off) % 26] - off + 26) % 26; }
    return pb[x];
}
static int count(const int *t, int n, int maxd, int doubles) {
    int k = 0;
    for (int i = 0; i + 1 < n; i++) {
        int d = (t[i] - t[i + 1] + 26) % 26; if (d > 13) d = 26 - d;
        if ((d >= 1 && d <= maxd) || (doubles && d == 0)) k++;
    }
    return k;
}
int main(int argc, char **argv) {
    if (argc < 3) { fprintf(stderr, "usage: %s M plaintext\n", argv[0]); return 1; }
    for (int w = 0; w < 5; w++) for (int i = 0; i < 26; i++) { fw[w][i] = W[w][i] - 'A'; bw[w][W[w][i] - 'A'] = i; }
    for (int i = 0; i < 26; i++) uk[i] = UKWB[i] - 'A';
    long M = atol(argv[1]); const char *pt = argv[2]; int n = (int)strlen(pt); if (n > 200) n = 200;
    long ge21 = 0, ge34 = 0, ge36 = 0, ind = 0; double sum1 = 0; int max1 = 0, max12 = 0, max012 = 0;
    for (long it = 0; it < M; it++) {
        int o[3], ring[3], pos[3], pb[26], perm[26], src[200], ct[200], g[3], ik[3];
        o[0] = rnd() % 5; do o[1] = rnd() % 5; while (o[1] == o[0]);
        do o[2] = rnd() % 5; while (o[2] == o[0] || o[2] == o[1]);
        for (int i = 0; i < 3; i++) { ring[i] = rnd() % 26; pos[i] = rnd() % 26; }
        for (int i = 0; i < 26; i++) { pb[i] = i; perm[i] = i; }
        for (int i = 25; i > 0; i--) { int j = rnd() % (i + 1), t = perm[i]; perm[i] = perm[j]; perm[j] = t; }
        for (int p = 0; p < 10; p++) { pb[perm[2 * p]] = perm[2 * p + 1]; pb[perm[2 * p + 1]] = perm[2 * p]; }
        for (int i = 0; i < 3; i++) g[i] = rnd() % 26;               /* indicator at a random Grundstellung */
        for (int i = 0; i < 3; i++) ik[i] = enc(o, ring, g, pb, rnd() % 26);
        if ((ik[1] - ik[0] + 26) % 26 == 1 && (ik[2] - ik[1] + 26) % 26 == 1) ind++;
        for (int i = 0; i < n; i++) src[i] = (pt[i] == '?') ? (int)(rnd() % 26) : pt[i] - 'A';
        for (int i = 0; i < n; i++) ct[i] = enc(o, ring, pos, pb, src[i]);
        int a = count(ct, n, 1, 0), b = count(ct, n, 2, 0), c = count(ct, n, 2, 1);
        sum1 += a; if (a > max1) max1 = a; if (b > max12) max12 = b; if (c > max012) max012 = c;
        ge21 += a >= 21; ge34 += b >= 34; ge36 += c >= 36;
    }
    printf("M=%ld  d1: mean %.2f max %d, >=21: %ld | d12: max %d, >=34: %ld | d012: max %d, >=36: %ld | "
           "ascending indicator: %.5f\n", M, sum1 / M, max1, ge21, max12, ge34, max012, ge36, (double)ind / M);
    return 0;
}
