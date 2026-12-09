# strasbourg1642: letter from Béziers to Strasbourg, 8 June 1642 (AVES Strasbourg, AA 1091), passages in a triad bigram cipher

Status: read from the decipherment of the time (written above every cipher group); key rebuilt here from it. Written up
(round 31 review, 9 Dec 2026). Outcome method: read from existing decipherment.
New cipher, not in `catalogue.json` or `research/leads.json` (checked 9 Dec 2026).

## The document

Archives de la Ville et de l'Eurométropole de Strasbourg (AVES), series AA, **AA 1091, ff. 107-108**: a French letter of
three pages, "Bezieres ce 8e Juin", endorsed on receipt "8. Junij 1642", signed "Vostre treshumble serviteur de L.",
to an unnamed "Monsieur" in Strasbourg who had written from Lyon with Messrs Roeder and Bökel. The writer is near the
French court during the siege of Perpignan: news of Richelieu's illness and departure, the King in camp with Noyers,
Chavigny, the siege and the two fleets off Barcelona and Collioure, Guiche's defeat; letters to be sent to him through
Matthieu Wolff at Lyon. No address leaf was photographed.

Six short passages are in cipher, each deciphered between the lines by a hand of the time:

| passage | place | cipher groups | written above |
|---|---|---|---|
| P1 | f. 107r l. 23 | 7 | La Barde |
| P2 | f. 107r l. 24 | 1 (39) | Strasb. |
| P3 | f. 107r l. 25 | 1 (25) | Noyers |
| P4 | f. 107r l. 27-28 | 18 | [a] des mauvais offices |
| P5 | f. 107r l. 29 | 17 | sinistres rapports |
| P6 | f. 107v l. 1-3 | 37 | nous sommes a la veille d'un grand changement |

81 cipher tokens: 79 bigrams (23 distinct forms) and 2 numbers. There is no cipher text without a gloss.

Images: reproductions sent for study by Benoît Jordan, archivist at the AVES, on 9 Dec 2026, through Brice Dudout's
request for the AA series. **No licence to publish: no image or crop is included here or may be added.** Cite
"Archives de la Ville et de l'Eurométropole de Strasbourg, AA 1091, ff. 107-108".

## The system (`key.tsv`)

The 24-letter alphabet is split into eight triads: **a-b-o, e-f-s, c-p-r, i-t-x, l-m-z, h-n-w, d-g-q, k-u-y**. Each plain
letter is written as the two other letters of its triad: a = bo, b = ao, o = ab; e = fs, f = es, s = ef; c = rp,
p = rc, r = cp; i = tx, t = ix; l = mz, m = lz; h = nw, n = hw; d = gq, g = dq; u/v = ky. The two letters are mostly
in alphabetical order (exceptions c = rp, p = rc). 18 letters occur in the letter; the other six (x = it, z = lm,
w = hn, q = dg, k = uy, y = ku) are fixed by the structure and marked "derived". Two numbers stand for names:
39 Strasbourg, 25 Noyers. Word division is kept; there are no nulls and no homophones (written variants of the same
bigram aside, below).

## Method and checks

1. Transcription (9 Dec 2026), two readers (separate model agents) blind to each other: one transcribed the cipher
   groups without using the letters written above them (`transcription.txt`), the other transcribed the gloss and the
   clear text without seeing the cipher transcription (`contemporary.txt`).
2. Alignment (`scripts/check.py`): each passage has exactly as many groups as gloss letters; **no bigram has two values**.
3. Key structure: 63 of the 79 bigrams as first read are exactly the pair the triads predict. The other 16 are forms
   this hand writes ambiguously: open o read v (bv for bo, 5 times), round s read r (fr for fs, 6), q read g (gg, gy for
   gq; dg for dq), and lz read ez once. bv = bo and lz were checked on the image (f. 107r l. 28-29, f. 107v l. 1-2);
   the others keep their first-read form in `transcription.txt` and are listed in `key.tsv` as "variant".
4. `scripts/decrypt.py` applies `key.tsv` to `transcription.txt` sign by sign: `decryption.txt` is identical, letter for
   letter, to the decipherment of the time (P4's first letter, whose gloss is under a blot, comes from the key).

This is a description of a key rebuilt from its own decipherment, not a blind test: with every group glossed, there is
no held-out text.

## Reading

`reading.md` (cipher words marked ⟦ ⟧) and `translation.md`. 18 cipher words (two of them the name numbers 39 and 25),
all read: 18 of 18, no hole, so the short-text floor is not needed (the PR's count of 15 was recounted at review). Context, from the clear text and not checked against other sources: La Barde is probably Jean de
La Barde, first clerk of Chavigny; Noyers is François Sublet de Noyers, secretary of state for war; the "great change"
is written five days before Cinq-Mars was arrested at Narbonne (13 June 1642).

## Prior art

`catalogue.json`, `research/leads.json`, `unsolved.htm`, the open pull requests and a code search of this repository
(9 Dec 2026): nothing on AVES series AA, AA 1091, La Barde 1642 or a triad cipher. DECODE: no Strasbourg record in the
repository's dumps (weak evidence; the public API has no field search). Brucker's printed inventory of the Strasbourg
municipal archives (1878) describes the AA series; it was not re-read for this note. No edition of the letter was found.

## Transcription doubts

The 16 bigrams kept in a first-read form that is not the triad pair (`key.tsv`, status "variant"). Their letters are
given by the gloss of the time in every case, so none is a hole in the reading; what is open is only the form of the
cipher letters on the image.

- bv for bo, 5 times (P4 groups 1 and 6, P6 groups 11, 13 and 25) - read: a; checked: image (f. 107r l. 27-28, f. 107v
  l. 1-2: an open o), decode, gloss.
- ez for lz, once (P4 group 5, f. 107r l. 28) - read: m; checked: image (lz), decode, gloss.
- fr for fs, 6 times (P4 group 3, P6 groups 9, 15, 19, 33, 35) - read: e; checked: decode, gloss; not re-checked on the
  image (r and round s are alike in this hand).
- gg for gq (P4 group 2), gy for gq (P6 group 27) - read: d; checked: decode, gloss; not re-checked on the image.
- dg for dq, twice (P6 groups 23 and 32) - read: g; checked: decode, gloss; not re-checked on the image.
- P4 group 1: its gloss letter is under a blot; the key gives a (bv = bo), which the sentence needs ("il attribue le
  tout a des mauvais offices").

## Escalation

- [x] siblings: the four key leaves of the same AVES batch (AA 960, AA 983, AA S 890a, AA 1084) were screened; none is
  linked to this letter.
- [x] clear-pages: the decipherment of the time is on the letter itself and gives every group.
- [x] known-keys: not needed; the key is rebuilt from the gloss and reproduces it.
- [x] print: no edition of the letter found; Brucker's 1878 inventory not re-read.
- [x] key-rebuild: done (`key.tsv`); six letters absent from the letter are fixed by the triad structure.
- [x] retry: not needed; nothing is unread.

## Remaining gaps

- none: every cipher group is read. Open questions outside the reading: the identity of the writer "de L." and of the
  Strasbourg recipient (blocker: not in the three images; no address leaf photographed), and the 10 unchecked variant
  bigram forms above (blocker: the images are held by the contributor for study only).

## Review (round 31, 9 Dec 2026)

`scripts/check.py` and `scripts/decrypt.py` rerun: 79 bigrams, 23 forms, no bigram with two values, 63 of 79 exact
triad pairs, `decryption.txt` reproduced. Cipher words recounted (18, not 15). The outcome method is "read from
existing decipherment": the contemporary gloss covers every cipher group, and the triad key was rebuilt from it here
(the key is a contribution, not the source of the reading). No person has checked the images; the reproductions were
sent by the AVES for study and cannot be published, so the page has no cipher crop.

## The rest of the batch (keys only, nothing linked)

The same batch holds four key leaves of the AA series, not linked to any ciphertext (our transcriptions of numeric and
letter ciphers were screened against them, with no fit): AA 960 (alphabet of numbers and astronomical signs), AA 983
("Memoria": letters and numbers for armies, commanders and Rhine towns, about 1634-1636), AA S 890a (German key of about
1620 with Kayser, Liga, Unio, electors, eight nulls) and AA 1084 (large German two-figure nomenclator, "Bavaria-Götz
1636" in Brucker). They are kept with the contributor and not added here.

Contributed by Brice Dudout with Claude (Anthropic): Claude Opus 5.5 agents transcribed (two separate readers) and
checked; no person has checked the images.
