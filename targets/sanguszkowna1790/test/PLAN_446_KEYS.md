# Plan: family keys applied unchanged to catalogue 446 (written 11 Dec 2026 before any key was applied)

Writer: AI agent (Claude Opus 5.5), main agent of output/sanguszkowna446_2026-12-11. Nothing here has been run yet.
Ciphertext: transcription/transcription_settled_v1.txt (sha256 2e09953746c50e00159dbdf2b750ef24d6c6c6c2bc7a54841f615b5ea462ff4c),
settled first choices; marks [n5] and [^] dropped; clear words and the doubtful word {<się>/s.U} left out.

## Keys considered (Sanguszko archive, ANK, held locally)
1. DECODE R7460 and R7461 (ASang 85/3, two copies of one alphabet key, graphic signs, simple substitution, a..z with
   ą, ę, ł). As read on the images by this agent: a=7, ą=ε, b=π, c=Q-like, d=0, e=r-like, ę=ц-like, f=ꝏ, g=overbar,
   h=ı, i=x, k=5, l=9, ł=6, m=2, n=crossed 4, o=4., p=θ, q=※, r=ρ, s=#, t=б, u=underline, w=~, x=λ, y=Ħ, z=ɔ.
   Applied unchanged = each sign of 446 that has the SAME shape as a key sign takes that key letter. Shape matches
   judged now, before applying: # -> s; L (lambda) -> x; P (pi) -> b; I (plain short stroke) -> h; X (x) -> i.
   No other 446 sign has a counterpart (3 is the mirror of ε, not the same shape; 8 is not ꝏ; O is not θ).
2. R7515 (ASang 163/19, numerical homophonic key, a=5/10/15 ...), the Potocka-to-Dunin numerical alphabet
   (targets/potocka1714) and a Mniszech-style letters-and-syllables number table: numerical keys. 446 is written in
   graphic signs; the only digit-like signs are 3 and 8. These keys cannot be applied unchanged to a sign text;
   recorded as not applicable, not as a miss.

## Measure and pass mark (key 1)
- Decode every cipher word with key 1; a word is "read" only if every sign in it has a key letter and the result is a
  word of the Polish corpus word list (Wolne Lektury 142 texts, sources/raw/pilot_catalogue_2026-12-11/wolnelektury,
  diacritics stripped, word seen >= 2 times) or the French word list of the repository (lang/lexicons/fr.json.gz).
- Pass: >= 50% of cipher words read. Control: 1,000 keys with the same five letters permuted among the five signs;
  the real share must also exceed the control maximum.
- Expected (stated now): a miss, because five shapes cannot spell most words. A miss does not rule out a family link.
Script: test/keytest446.py; result test/RESULT_keytest_R7460.json.
