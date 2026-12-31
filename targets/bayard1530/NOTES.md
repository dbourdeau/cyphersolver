# Gilbert Bayard (Malines) to Anne de Montmorency, 27 December 1530 (BnF Français 2976 f. 7)

Status: in progress

## Source

- BnF, Français 2976, f. 7r-v (Gallica ark `btv1b9059844d`, views 13-14). Original letter, signed "Gilbert Bayard",
  dated "A Malynes le xxvii jour de decembre". The printed catalogue (Ancien fonds, vol. I, 1868) lists it as item 3
  of the volume: Bayard to Montmorency, Malines, 27 Dec (f. 7).
- The year is 1530. The clear text speaks of the election of the King of the Romans, rumoured to be held "a Coulongne
  apres ceste prochaine feste des Roys" (Ferdinand was elected at Cologne on 5 January 1531), and of the day when
  "le corps de feue madame l'archiduchesse" is to be moved (Margaret of Austria died at Malines on 1 December 1530).
- Found 28 Dec 2026 from the machine-text cipher flags of the Voynich provenance session (second list), then from
  the printed catalogue entry. See `research/voynich_byproducts_2026-12-27/README.md`.

## The cipher

About 30 lines on f. 7r and 17 on f. 7v, after a clear opening of four lines. Signs are letter-like and drawn
symbols (Δ, ∓, ʒ, □, a circled m, φ, 7, 6, 9 ...), with a few words left in clear Latin-looking form ("Bellum",
"quare"). **A contemporary decipherment is written between the lines**, word by word, over most of the text.

The same volume holds the original of `targets/bayard1526` (f. 4r, Toledo, 5 January 1526), whose two cipher lines
use signs of the same pool.

## Prior art

- Not in DECODE (`known.py` on Bayard, 2976, Malines, 28 Dec 2026), not in Tomokiyo's "French Ciphers during the
  Reign of Francis I" (francis.htm, fetched 28 Dec 2026: only the Clairambault 325 copy of the Toledo letter), not in
  Lasry's list (GL.htm, fetched 28 Dec 2026).

## The Toledo original (f. 4r), checked 28 Dec 2026

The two cipher lines of f. 4r (sharp crops `pct:19,64,37,7` and `pct:52,64,37,7`, 1500 px) read, sign by sign, before
comparing with `targets/bayard1526/ct.txt`:

    L1 Φ 5 7 ɗ δ 5 ξ R 7 n o ɓ ϑ ξ ơ η ⓜ
    L2 ∂ k n y Δ ε ∓ mᵐ q ⴸ p x ∂ 7 ξ ⓜ ε mᵐ x ∓ ⓐ Δ ɡ 7 ϖ φ ɸ Δ ∓ ɓ φ η ɣ ε ∂ ɣ s φ̂ ϖ

56 signs, as in the copy, and they correspond one for one with the copy's 56. The copyist's line breaks differ
(three lines against two) and his labels name the same shapes differently (copy L = ɗ, Pt = φ̂, CM = ⓜ). No
decipherment on the original. A later hand wrote a two-word note in the right margin beside the lines (not read).

## Transcription (28 Dec 2026)

Two readings were made separately from the same crops and the same labels (`legend.md`), by two agents that did not
see each other's file: `transcription_A.md` and `transcription_B.md`. Both find 44 cipher lines (32 on f. 7r, 12 on
f. 7v): 1,380 and 1,377 positions. `compare.py` aligns them line by line: 86.7% of signs are the same (1,169 of
1,349 after dropping dividers), about 92% on f. 7r lines 1-21, which were read from the sharp crops. Most differences
are labels, not readings: A's ME is B's m (16 times), A's small closed 8 is B's 5 (10 times). The right part of f. 7r
lines 22-28, all of lines 29-32 and all of f. 7v were read from the whole-page images (about 3x less sharp), because
those crops had not come; they must be read again from the crops.

## What the glosses show

- **The decipherer wrote each gloss above the line it explains**, not below. On line 11, "a" stands over its first
  sign b, "lempereur" over the plain word {Bellum}, and "pour" over the next two signs. Both readers had first
  recorded the glosses under the line above.
- **{Bellum} is a code word for l'Empereur.** The other plain words ({gnare}, {quare}) are probably code words too.
- **Not one letter per sign.** "pour" sits over two signs (x N), "payement" over five (ME SQ N CM z), "pardonne" over
  about five. A homophonic solver with one letter per sign (`anneal.py`, fr-1530-despatches 5-gram, f. 7r lines
  1-21, 636 signs, 47 kinds, 12 restarts of 150,000 steps) finds no French: best -2.72 a sign, every restart
  different. The keys of Nicolas Raince for the same correspondence (1526, 1529; `targets/raince`) have homophones,
  nulls and word-signs (the 1529 key has 16: pour, par, que, de, les ...), so the Malines key probably does too.
- **The glosses are partial and compressed.** The decipherer wrote single words or groups here and there, not a
  running text, in a hand about half the size of the signs: "pardonnemens" (or "pardonnement") on line 11 covers
  about five signs (ME 5 h 7P -), "dont" on line 12 three (e x p). Lines 1-8 of f. 7r have no gloss at all.
  Words read with some confidence, f. 7r: line 11 "a lempereur pour" (b {Bellum} ME x N), a small y-like letter
  over TRI, "pardonnemens", "tout" (over K N); line 12 "somme" (over CM TH {gnare}), "de", "dont" (e x p), a word
  ending "-ou-" (over / x c); line 13 "parcy" (ME 5 DEL d); line 14 "ainsy", "quil", "pay..." (ME 5 TRI ...);
  line 15 "avoyne"; line 16 "payem[ent]", "tant suy"; a name "Knevet" (Knyvet?) above line 15. The rest are letters
  and fragments; see `gloss_alignment_C.md` for the letter-by-letter placements.

## Solver runs and key tests (28 Dec 2026, afternoon)

- `gloss_alignment_C.md`: a third agent placed each gloss letter over a numbered sign (f. 7r lines 8-23). Pairs
  that recur: ME under the p of p-words (pour, parcy, pardonne..., pay...), x under o (pour, dont), DEL under r
  (pour, parcy), 5 under a (parcy, pay...), TRI perhaps y (line 11 "pour y", line 14 "pay..."). Most other signs
  drew several letters each, because the glosses run about two letters to a sign.
- Syllable anneal (`anneal_syl.py`: each sign a letter or one of 50 common bigrams, mean 5-gram log-probability per
  letter): -2.16 and -2.31 a letter, but the output is repeated "ententes..." groups, not French.
- One-letter anneal with the cribs fixed (b=a, ME=p, x=o, N=u, DEL=r; and with 5=a): -2.85 and -2.72 a sign, no
  French. The clear part of the same letter scores -2.02 a letter with this model, so real text would stand out.
- Raince's 1529 key (Tomokiyo; same correspondence): a different alphabet. Only its "et" word-sign looks like rc.
- Conclusion so far: the key mixes letters with syllable or word signs, and a plain solver does not find it. The next
  step is a constrained solve: read every gloss word with the sign under its first and last letter, then let each sign
  take a value of one to three letters that satisfies all the glossed words at once, and score the unglossed lines
  1-8 and f. 7v with the language model. The sharp crop of the right half of f. 7r lines 21-28 and four crops of f. 7v came on 28 Dec (13:22-13:42); f. 7r lines 29-32 still need theirs.

## Remaining gaps

- the whole cipher (f. 7r about 32 lines, f. 7v 12 lines, about 1,380 signs) - workable: the glosses give word
  cribs for f. 7r lines 9-32; key rebuilt on 31 Dec 2026 (`dudout/key-3112/`), no edited reading yet; f. 7v and lines 22-28 to be re-read from the sharp crops; lines 29-32 need sharp crops (BnF refused on 28 Dec).

## Escalation

- siblings: f. 4r (Toledo, 1526, `targets/bayard1526`) is in the same signs; no other Bayard cipher letter seen in
  fr. 2976 views 8-14. Not yet: the rest of fr. 2976 (views 15-19 deferred after BnF refusals).
- known keys: Raince 1526 and 1529 (no fit), Calvimont 1525 (no fit, bayard1526).
- print: not yet searched for this letter (Champollion-Figeac 1847 printed the Toledo letter without its cipher).
- key rebuild: done on 31 Dec 2026 (`dudout/key-3112/`): 0.932 agreement on f. 7v, best shuffled key 0.302.
