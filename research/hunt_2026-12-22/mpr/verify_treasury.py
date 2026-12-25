"""Do records 168427 and 168271 use the treasury code of 168260? The 35 known values run in alphabetical order with the numbers, so a group's
number brackets its word. For ten groups the clear words suggest a word; count how many stand in the bracket that word needs, against 20,000
shuffles of the telegram's own numbers. The ten words were chosen with the brackets in view, so the shuffle figure overstates the case."""
import bisect, json, random, re, sys
from pathlib import Path
sys.stdout.reconfigure(encoding="utf-8"); random.seed(4)
K = json.loads((Path(__file__).resolve().parent / "keys.json").read_text(encoding="utf8"))["treasury_1916_17"]
N = sorted(map(int, K))
G = {168427: "11951 15763 20149 15978 23799 4361 10324 18853 17902 12256 24701 23799 3361 10324 18853 10324 17982 13301 15057 14556 12256 18323 10324 "
             "6200 17902 9835 6973 5880 6860 19184 8765 14597 19839 24576 7365 16779 22299 18853 17902 8398 10324 7143 21693 25087 15763 23169 9483 15376 13007 10373",
     168271: "10248 20351 18737 21451 19818 27905 21020 9137 23852 24700 26862 18831 19828 10108"}
G = {k: list(map(int, v.split())) for k, v in G.items()}
W = {168427: [(10324, "contos", "247 _ ; 243 _ adiantados", 10205, 10484), (18853, "mil", "deficit é _ contos; 50 _ libras", 18645, 18916), (17902, "libras", "249 mil _ ; 50 mil _", 17577, 17983),
              (17982, "liquidado", "tenho _ e não", 17577, 17983), (21693, "providências", "peço V.Exa _ s", 21599, 22191), (25087, "urgentes", "providências _", 24867, 99999)],
     168271: [(18831, "meu", "que merecer _ ofício 80", 18645, 18916), (19828, "ofício", "meu _ 80", 19601, 19999), (10108, "confidencial", "80 _ 26 março 1914", 9787, 10190),
              (24700, "transferência", "pretende novamente _", 24562, 24867)]}
for t in G:
    print(t, len(G[t]), "groups,", len(set(G[t])), "different; known values:", [g for g in G[t] if g in N])
    for g, w, c, a, b in W[t]:
        i = bisect.bisect(N, g); print("  ", g, w, "|", c, "| between", K[str(N[i-1])], "and", K[str(N[i])] if i < len(N) else "(end)", a < g < b)
print("shared by the two:", set(G[168427]) & set(G[168271]))
hit = 0; T = 20000; best = 0
for _ in range(T):
    s = 0
    for t in G:
        u = sorted(set(G[t])); m = dict(zip(u, random.sample(u, len(u)))); s += sum(a < m[g] < b for g, _, _, a, b in W[t])
    hit += s >= 10; best = max(best, s)
print("all 10 in the right bracket; shuffles with 10:", hit, "of", T, "; best shuffle:", best)
