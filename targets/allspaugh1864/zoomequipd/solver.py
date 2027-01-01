"""Decipher a one-sign-per-letter hand from uncertain copies, with no key, no crib and no dictionary.

A hidden Markov model: the plain letters are hidden, the signs are seen, and the whole table P(sign | letter) is learnt by EM.
- A sign may stand for several letters and a letter for several signs, so look-alikes, variants and misreadings need no special rule.
- Each sign can be given as weights over several shapes ("probably this, perhaps that"), or as unread.
- A comma or stop before a sign is a hint of a word break, not a certainty: breaks may be missing or false.
Two stages: many random starts with a letter-pair model, then the best go on with a letter-triple model. CPU only; needs numpy and numba.

    solve(pack(lines, kinds), P2, P3, seed)     lines: [[({shape: weight} or None, mark before?), ...], ...];  P2, P3 = lm(words)

demo.py runs it on English put into a made-up cipher."""
import numpy as np, re, os, json
from numba import njit, prange
AZ = 'abcdefghijklmnopqrstuvwxyz'; SP = 26

def lm(words, w3=(0.75, 0.2, 0.04, 0.01), minor=None, share=0.0):
    """letter triple model over 26 letters + space, interpolated. minor: a second word list mixed in with weight share"""
    def cnt(ws):
        s = np.array([SP, SP] + [c for w in ws for c in [ord(x) - 97 for x in w] + [SP]]); c = np.zeros((27, 27, 27)); np.add.at(c, (s[:-2], s[1:-1], s[2:]), 1); return c
    C = cnt(words); C /= C.sum()
    if minor is not None: D = cnt(minor); C = (1 - share) * C + share * D / D.sum()
    n = 1e5; C *= n; u = C.sum((0, 1)); u /= u.sum(); b = C.sum(0); lam = lambda t, k: t / (t + k)
    P2 = np.zeros((27, 27))
    for i in range(27): t = b[i].sum(); l = lam(t, 20); P2[i] = l * b[i] / max(t, 1e-9) + (1 - l) * u
    P3 = np.zeros((27, 27, 27))
    for i in range(27):
        for j in range(27): t = C[i, j].sum(); l = lam(t, 40); P3[i, j] = l * C[i, j] / max(t, 1e-9) + (1 - l) * P2[j]
    P2 = 0.995 * P2 + 0.005 / 27; P3 = 0.995 * P3 + 0.005 / 27
    return P2, P3

@njit(fastmath=True, cache=True)
def em2(O, U, B, S, E, P2, miss, false, it, alpha, upd):
    """letter-pair EM. O: (n, K) weights, U: unread, B: mark before the sign, S: line start. returns log likelihood, E"""
    n, K = O.shape; ll = 0.0
    f = np.zeros((n, 26)); b = np.zeros((n, 26)); L = np.zeros((n, 26)); sc = np.zeros(n)
    T = np.zeros((2, 26, 26))
    for i in range(26):
        for j in range(26):
            sp = P2[i, 26] * P2[26, j]; T[0, i, j] = (1 - miss) * P2[i, j] + miss * sp; T[1, i, j] = false * P2[i, j] + (1 - false) * sp * 5
    for r in range(it):
        for t in range(n):
            for l in range(26):
                if U[t]: L[t, l] = 1.0
                else:
                    x = 0.0
                    for k in range(K): x += O[t, k] * E[l, k]
                    L[t, l] = x + 1e-12
        ll = 0.0
        for t in range(n):
            z = 0.0
            for j in range(26):
                if S[t]: x = P2[26, j]
                else:
                    x = 0.0
                    for i in range(26): x += f[t - 1, i] * T[B[t], i, j]
                f[t, j] = x * L[t, j]; z += f[t, j]
            for j in range(26): f[t, j] /= z
            sc[t] = z; ll += np.log(z)
        if not upd: return ll, E
        C = np.full((26, K), alpha)
        for t in range(n - 1, -1, -1):
            if t == n - 1 or S[t + 1]: b[t, :] = 1.0
            else:
                for i in range(26):
                    x = 0.0
                    for j in range(26): x += T[B[t + 1], i, j] * L[t + 1, j] * b[t + 1, j]
                    b[t, i] = x / sc[t + 1]
            if not U[t]:
                for l in range(26):
                    g = f[t, l] * b[t, l] / L[t, l]
                    if g > 1e-9:
                        for k in range(K): 
                            if O[t, k] > 0: C[l, k] += g * O[t, k] * E[l, k]
        for l in range(26): E[l] = C[l] / C[l].sum()
    return ll, E

@njit(fastmath=True, cache=True)
def em3(O, U, B, S, E, P3, miss, false, it, alpha, upd):
    """letter-triple EM, state (letter or space before, letter). returns log likelihood, E, letter posteriors"""
    n, K = O.shape; F = np.zeros((n, 27, 26)); G = np.zeros((27, 26)); H = np.zeros((27, 26)); L = np.zeros((n, 26)); post = np.zeros((n, 26)); sc = np.zeros(n); ll = 0.0
    for r in range(it):
        for t in range(n):
            for l in range(26):
                if U[t]: L[t, l] = 1.0
                else:
                    x = 0.0
                    for k in range(K): x += O[t, k] * E[l, k]
                    L[t, l] = x + 1e-12
        ll = 0.0
        for t in range(n):
            F[t] = 0.0
            if S[t]:
                for j in range(26): F[t, 26, j] = P3[26, 26, j] * L[t, j]
            else:
                a = false if B[t] else 1 - miss; s = (1 - false) * 5 if B[t] else miss
                for h in range(27):
                    for i in range(26):
                        v = F[t - 1, h, i]
                        if v > 1e-12:
                            for j in range(26): F[t, i, j] += v * a * P3[h, i, j]
                            w = v * s * P3[h, i, 26]
                            for j in range(26): F[t, 26, j] += w * P3[i, 26, j]
                for h in range(27):
                    for j in range(26): F[t, h, j] *= L[t, j]
            z = F[t].sum(); F[t] /= z; sc[t] = z; ll += np.log(z)
        C = np.full((26, K), alpha)
        for t in range(n - 1, -1, -1):
            if t == n - 1 or S[t + 1]: G[:] = 1.0
            else:
                u = t + 1; a = false if B[u] else 1 - miss; s = (1 - false) * 5 if B[u] else miss
                for h in range(27):
                    for i in range(26):
                        x = 0.0; y = 0.0
                        if F[t, h, i] > 1e-12:
                            for j in range(26): x += P3[h, i, j] * L[u, j] * H[i, j]; y += P3[i, 26, j] * L[u, j] * H[26, j]
                        G[h, i] = (a * x + s * P3[h, i, 26] * y) / sc[u]
            H[:] = G
            for l in range(26):
                g = 0.0
                for h in range(27): g += F[t, h, l] * G[h, l]
                post[t, l] = g
                if not U[t] and g > 1e-9:
                    for k in range(K):
                        if O[t, k] > 0: C[l, k] += g * O[t, k] * E[l, k] / L[t, l]
        if upd:
            for l in range(26): E[l] = C[l] / C[l].sum()
    return ll, E, post

@njit(parallel=True, cache=True)
def starts(O, U, B, S, P2, E0, miss, false, it, alpha):
    R = E0.shape[0]; out = np.zeros(R)
    for r in prange(R):
        l, e = em2(O, U, B, S, E0[r].copy(), P2, miss, false, it, alpha, True); E0[r] = e; out[r] = l
    return out

@njit(parallel=True, cache=True)
def finish(O, U, B, S, P3, E0, miss, false, it, alpha):
    R = E0.shape[0]; out = np.zeros(R); post = np.zeros((R, O.shape[0], 26))
    for r in prange(R):
        l, e, p = em3(O, U, B, S, E0[r].copy(), P3, miss, false, it, alpha, True); E0[r] = e; out[r] = l; post[r] = p
    return out, post

def pack(lines, kinds):
    """lines: [[(dict kind -> weight or None, mark before)]] -> arrays"""
    ix = {k: i for i, k in enumerate(kinds)}; n = sum(map(len, lines)); O = np.zeros((n, len(kinds))); U = np.zeros(n, np.bool_); B = np.zeros(n, np.int64); S = np.zeros(n, np.bool_); t = 0
    for l in lines:
        for i, (w, m) in enumerate(l):
            for k, v in (w or {}).items():
                if k in ix: O[t, ix[k]] += v
            U[t] = O[t].sum() <= 0; B[t] = int(m); S[t] = i == 0; t += 1
    return O, U, B, S

def solve(P, P2, P3, seed=0, R=800, it2=60, keep=16, it3=25, miss=0.09, false=0.04, alpha=0.02):
    O, U, B, S = P; rng = np.random.default_rng(seed); K = O.shape[1]; base = O.sum(0) + 0.5; base /= base.sum()
    E = rng.dirichlet(np.full(K, 0.7), size=(R, 26)) * 0.5 + 0.5 * base; E /= E.sum(2, keepdims=True)
    a = starts(O, U, B, S, P2, E, miss, false, it2, alpha); top = np.argsort(-a)[:keep]; E = E[top].copy()
    l, post = finish(O, U, B, S, P3, E, miss, false, it3, alpha); o = np.argsort(-l)
    return l[o], E[o], post[o]

def loglik(P, E, P3, miss=0.09, false=0.04): return em3(*P, E.copy(), P3, miss, false, 1, 0.02, False)[0]
