# Le Matin, Petite correspondance, the "M." notices, 28 November 1894 - 19 January 1895 (catalogue 9646-9647)

Status: read in part (14 Dec 2026; recounted 17 Dec 2026 with the five printings of issue #2576; recounted 20 Dec 2026 with c = b and t = g in `key.tsv`): 102 of 114 cipher words read from the key unchanged (0.895, strict count of the read bar); every one of the 12 holes has an outside blocker. The January pair alone 46 of 51 (0.902), its other 5 read after a marked one-letter correction of the print. Key recovered from ciphertext-only; key state: recovered (mixed substitution, `key.tsv`).

Class since 1 Jan 2027: **read (at least 75% of the cipher words)**, by the thresholds of README Conventions; the counts are unchanged. Lines that cite the 95% bar are older.

Two notices in the *Petite correspondance* column of *Le Matin* (Paris), page 4: catalogue 9646 (13 January 1895,
headed "M. M.") and 9647 (19 January 1895, headed "M."). Both are almost wholly in cipher, with day numbers in clear,
and both use one key, so they are one target (writeup skill, "One key, one entry"). The writer is a man ("Je suis
toujours tout à toi", masculine *tout*) writing to a woman (*adorée*).

Five earlier printings in the same key and column, headed MM. or M. M., were found by minimumnz (issue #2576, 17 Dec
2026) and added here: 28 and 29 November 1894 (one text printed twice), 19 December and 26 December 1894, and
3 January 1895. They are not catalogue entries; same key, so they join this target. The man writes again (*Bien
portant*, 26 Dec; *heureux*, 3 Jan) to the woman (*contente*, *portante*, 28 Nov; *toi seule*, 3 Jan).

## Credit

minimumnz (with OpenAI Codex, Python and OpenCV; no person checked the facsimiles) found the five printings by
matching the column headings and the envelope cut as templates on 166 page-4 scans of winter 1894-95, transcribed
them, decoded them with `key.tsv` and proposed c = b (issue #2576). Credited as new cipher and transcription for those
printings. The PR review of 17 Dec 2026 and this intake changed five readings on the crops (Transcription doubts; yil, which #2576 gives as yll, is the fifth).

## Sources

BnF Europeana OCR export (`.archive850/le_matin.zip`, `1895/<date>/<date>.metadata.fulltext.json`,
`contentAsText[3]`) to find the notices; Gallica facsimiles, page 4 (`f4`), through `openapi.bnf.fr` IIIF for the
transcription: 13 Jan `bpt6k556120v` (crop `pct:2,84,19,5`), 19 Jan `bpt6k5561264` (column 1, about 84% down).
The printings of #2576 (IIIF regions of view f4): 28 Nov 1894 `bpt6k556074s` (103,6373,906,316), 29 Nov
`bpt6k5560755` (103,3986,906,320), 19 Dec `bpt6k556095v` (107,5794,883,394), 26 Dec `bpt6k556102x`
(86,4501,885,395), 3 Jan 1895 `bpt6k556110h` (1510,6650,760,510).
Crops are in `img/` (git-ignored). Each notice was found by OCR-matching strips of the page (easyocr).

## Text and reading

`transcription.txt` (as printed), `cipher_words.txt` (the cipher groups), `texts/<date>.cipher.txt` (letters, for
the length counts), `decryption.txt` (key output), `reading.md`, `translation.md`.

- 13 Jan: *M. M. J'ai re[ç]u tes 2 lettes et écrit dans numéro du 2 janvier. J'attendais moi-même nouvelle lette
  avec fièvre. Je suis toujours tout à toi, a[d]orée.*
- 19 Jan: *M. Es-tu malade ? As-tu lu nu[m]éros 3 et 13 janvier et lette de lundi au Président ? Je lui écris encore
  aujourd'hui. J'irai diman[c]he te vo[i]r. Je t'aime.*
- 28 Nov 1894 (and 29 Nov): *MM. Sans nouvelle depuis Paris, es-tu contente ou [?non] [..] de Nevers, et bien
  portante ? Passeras-tu par Clermont ? Je t'aime, à t[o]i.*
- 19 Dec 1894: *M. M. Reçu tes 2 lettes. Repose-toi de grâce, soigne-toi. Je te tend les bras. Je t'aime.*
- 26 Dec 1894: *M. M. Bien portant, mais s. tr. loin d. toi. Voudrais te voir, t'écrire, repr. courage. **Je t'aime**.*
  (one cipher group).
- 3 Jan 1895: *M. M. Je [s]uis heureu[x] de [?ton] amour et je t'aime toi seule de toute mon âme. J'irai te voir,
  v[e]u[x]-tu ? À toi.*

Counts (measured, 20 Dec 2026): 114 cipher groups in six texts, the 29 Nov reprint not counted again (23 + 17 + 1
+ 22 + 25 + 26 for 28 Nov, 19 Dec, 26 Dec, 3 Jan, 13 Jan, 19 Jan; the 17 Dec count gave 28 Nov 24 groups, but the
transcription and `cipher_words.txt` have 23); 102 read from `key.tsv` unchanged (0.895), 12 holes. The new printings:
28 Nov 20 of 23 (*a a* is probably *non* with its middle letter dropped: [?non] and [..]; t[o]i), 19 Dec 17 of 17,
26 Dec 1 of 1, 3 Jan 18 of 22 ([s]uis, heureu[x], [?ton], v[e]u[x]); 28 Nov and 3 Jan are read in part, 19 Dec and
26 Dec read. (17 Dec: 99 of 115, with bien, grâce, soigne, bras counted as holes; c = b and t = g went into `key.tsv`
on 20 Dec, Maintainer decisions.) The January pair, unchanged: 51 cipher groups (25 + 26),
219 letters (110 + 109); 46 groups read from the key as printed,
5 only after a one-letter correction of the print (holes under the read bar, since the key was rebuilt here).
Per notice: 13 Jan 23 of 25 (two holes, read under the short-text floor), 19 Jan 23 of 26 (three holes, read in
part). Key replay (`docs/_replay.py`): reproduces, every difference marked; five letters differ from the key output (one per
corrected word), so 214 of 219 are its output unchanged (the replay's own count, 216, leaves out the two letters
with no key value, u and q).

## System and key

Simple substitution with a mixed alphabet, whole words, word division kept, apostrophes dropped (*Osl* = J'ai,
*Oekzl* = Je lui), numbers in clear. Cipher -> plain (`key.tsv`): a n, b h, c b, d p, e e, f o, g f, h c, j r, k l, l i,
n d, o j, p v, r m, s a, t g, v s, x u, y t, z u. c b (*clea* bien on 28-29 Nov, *cjsv* bras on 19 Dec; proposed by
minimumnz) and t g (*tjshe* grâce, *vfltae* soigne on 19 Dec) were proposed on 17 Dec 2026 and moved into `key.tsv` on
20 Dec 2026 (Maintainer decisions). Still proposed, not in `key.tsv` (`key_proposed.tsv`): u x (*bezjezu* heureux;
*p?zu* veux on 3 Jan has its second letter hidden; plain x had no cipher letter, and u had none except as the slip
in *sufjee*). It is injective with the key but rests on one clean word, so the words that need it are holes. Plain u has two cipher letters: x on 13 Jan (and z once, *jebz*),
z throughout 19 Jan. Plain e is enciphered as itself. No ordering of the alphabet (keyword, shift, reversal) was
found; the key is recorded as random.

The B. B. series in the same column (lematin1895auffay, Caesar shift 15, from 1 February 1895) and the L. 13
notices (lematin1895l13, Atbash) use other keys.

## How the key was found

1. The B. B. shift and Atbash give nothing.
2. *osaplej* follows the day numbers 2 and 13: read as *janvier* (o j, s a, a n, p v, l i, e e, j r).
3. *yfxofxjv* has the pattern of *toujours* (y t, f o, x u, v s); *Osl* = J'ai, *ey* = et, *yev* = tes.
4. The rest followed word by word: *nsav* dans, *axrejf* numéro, *afxpekke* nouvelle, *glepje* fièvre, *rsksne*
   malade, *Djevlneay* Président, *szofzjnbzl* aujourd'hui (b h, n d), *ehjly* écrit (h c).

## Checks

- Key replay: reproduces, every difference marked (`replay.tsv`).
- `docs/_validate.py` (rerun 17 Dec 2026 with the new printings, `key.tsv` only): 533 letters with a key value
  (the 29 Nov reprint included, so the 28 Nov text counts twice), fr-modern, reading -2.13 per letter, random keys
  -6.574 (z 6.5); verdict pass (recorded in `profile.json`). Before: 217 letters, -2.19, z 6.9.
  Rerun 20 Dec 2026 with c = b and t = g in `key.tsv`: 538 letters with a key value, reading -2.114, random keys
  -6.895 (z 6.5), shuffled refit -4.192 (z 22.2); verdict pass.
- Context: the 19 Jan notice asks *Es-tu malade ?* and promises a visit on Sunday; the clear words (2, 3, 13, the
  days of January) fit the dates of the issues.

## Transcription doubts

The five holes, each a single letter of the print against the key:
- jebz (13 Jan) - read: re[ç]u; checked: image, decode; b is h in this key (*szofzjnbzl*); the cedilla word has no cipher letter of its own.
- sufjee (13 Jan) - read: a[d]orée; checked: image, decode; u has no value in the key, d is n: a handwritten n read as u.
- azkejfv (19 Jan) - read: nu[m]éros; checked: image, decode; k is l in this key, m is r: handwritten r read as k.
- nlrsanbe (19 Jan) - read: diman[c]he; checked: image, decode; the sixth letter should be h (c): handwritten h read as n.
- pfqj (19 Jan) - read: vo[i]r; checked: image, decode; q has no value in the key, i is l.

The slips all look like a compositor reading a handwritten copy (n/u, h/n, r/k), not like errors of the key.
- keyye (13 and 19 Jan), keyyev (13 Jan) - read: lette, lettes (the writer's spelling of lettre); checked: image, decode;
  three times the same, so not a slip of the print; read as written and not counted as holes.

The printings of Nov 1894 - Jan 1895 (issue #2576; re-read on the IIIF crops at 2x by the PR review of 17 Dec 2026
and this intake):
- kev (19 Dec) - read: les; checked: image, decode, transcription (#2576 has key); the third letter is v on the crop, so *je te tend les [b]ras* needs no repair of les.
- vfltae (19 Dec) - read: soi[g]ne; checked: image, decode, transcription (#2576 has vlltae); the second letter has the crossbar of f.
- srfzj ey oe (3 Jan) - read: amour et je; checked: image, decode, transcription (#2576 has oy); ey as elsewhere.
- sre (3 Jan) - read: âme; checked: image, decode, transcription (#2576 has src); the last letter is e, so the issue's counterexample to c = b goes.
- p?zu (3 Jan) - read: v[e]u[x]; checked: image, decode, transcription; the second letter is obscured, u has no value in `key.tsv` (u = x proposed).
- yz ? (3 Jan) - read: tu ?; checked: image, decode; the ? is a question mark (*veux-tu ?*), not a letter.
- jzlv, gfd (3 Jan) - read: [s]uis, [?ton]; checked: image, decode, transcription; both clear on the crop; jzlv gives ruis (j for v) and gfd gives fop, which no single-letter change makes ton.
- a a / u a (28 / 29 Nov) - read: [?non] [..]; checked: image, decode, transcription; a mark between the two a's on 28 Nov may be a broken f (non); 29 Nov prints u a.
- yil (28 Nov; 29 Nov yil or yfl) - read: t[o]i; checked: image, decode, transcription (#2576 has yll); the crossbar of a possible f on 29 Nov is faint, so the word stays a hole.
- yean (19 Dec) - read: tend; checked: image, decode; the writer's spelling of tends, as lette for lettre; not counted as a hole.

Re-checked 20 Dec 2026 on the full-resolution IIIF crops, enlarged 2-7x (`img/`):
- azkejfv, nlrsanbe, pfqj (19 Jan), jebz, sufjee (13 Jan) - read: nu[m]éros, diman[c]he, vo[i]r, re[ç]u, a[d]orée; checked: image, decode; printed as transcribed, so they stay corrections of the print.
- a a / u a (28 / 29 Nov) - read: [?non] [..]; checked: image, decode; 28 Nov prints a small mark before each a, 29 Nov u a.
- yil (28 and 29 Nov) - read: t[o]i; checked: image, decode; no crossbar of f on either printing.
- jzlv, gfd, p?zu (3 Jan) - read: [s]uis, [?ton], v[e]u[x]; checked: image, decode; the j of jzlv is blurred but not v, gfd is clear, the second letter of p?zu is under the tail of the drop cap M.

The OCR export reads 3 and 13 as "1" and "18", *osaplej* (19 Jan) as "osaplei", *ljsl* as "Jjsl", *axrejf* as
"axreif", *keyye* (13 Jan) as "keyve", *eahfje* as "eahïje"; the facsimiles settle each.

## Context

The 19 January notice is followed, in the next paragraph of the column, by an unsigned notice in clear: *Pas
dimanche. Pas sûr non plus le 27. Punition. M'ennuie à mourir. Que devenez-vous ? Ecrire. Pense à vous.* It answers
nothing in M.'s text for certain and is not counted. Who "the President" is, and which issue "numéro du 2 janvier"
means, is not known. Corrected 17 Dec 2026 (issue #2576): Le Matin of 3 January 1895 does have a Petite
correspondance on page 4, at the foot of column 3 under the envelope cut, and an M. M. notice in this key is in it, so
"numéros 3 et 13 janvier" of the 19 January notice are both M.'s notices in this paper. The earlier note (no section on
page 4 of 3 Jan, from the OCR export and a look around Mariages / Annonces légales) was wrong. 2 January is still not
found; M.'s notice of that day may be in another paper or missed by the searches.

## Prior art

Catalogue vetting (13 Dec 2026): no DECODE, Cryptiana, Lasry, HistoCrypt or Cryptologia match. Web searches (14 Dec
2026) for *osaplej*, *yfxofxjv* and for ciphered notices in Le Matin found nothing. The Figaro Petite Correspondance
database covers another paper. No earlier reading is known.

## Remaining gaps

- bezjezu, p?zu (2 groups, 3 Jan) - blocker: too-short; they need u = x (`key_proposed.tsv`), which rests on one clean word (p?zu also has a letter hidden by the drop cap), and printed u is a known slip in these notices; no other text in this key is known to test it (OCR sweeps of four Paris dailies, 20 Dec 2026).
- a a (2 groups, 28 Nov), yil (28 Nov), jzlv and gfd (3 Jan) - blocker: needs-physical-access; dropped or wrong letters of the print, re-checked on enlarged crops 20 Dec 2026; the Gallica print is the only witness online.
- jebz, sufjee, azkejfv, nlrsanbe, pfqj (5 groups) - blocker: needs-physical-access; read only after a one-letter correction of the print, which shows the slip in each (re-checked 20 Dec 2026); the Gallica print is the only witness online, and only the copy handed to the paper could settle the compositor's slips.
Not cipher: M. M. / M. and the "Président" are not identified.

## Escalation

- [x] siblings: every Petite correspondance section of Le Matin 1893-1897 in the OCR export decoded with this key found no other notice, but the OCR misses notices: minimumnz's template search of 166 page-4 scans (#2576) found five printings of Nov 1894 - Jan 1895, added 17 Dec 2026. 20 Dec 2026: an OCR-tolerant scan (tokens within one edit of 24 long cipher groups, two per page, and the pattern of *Oe yslre*) of every page of Le Matin 1893-1896 found the six known texts again and nothing else, and of L'Écho de Paris, Le Gaulois and Le Petit Parisien 1894-1895 (`.archive850` OCR exports) found nothing. Le Matin of 2 January 1895 (`bpt6k556109k`) has no Petite correspondance on page 4 (image seen), so the "numéro du 2 janvier" is in another paper or is the notice printed on 3 January. Le Journal, Le Figaro, Gil Blas and Le Petit Journal are not in the exports and were not swept
- [x] clear-pages: the clear numbers and days fix *janvier*; the issue of 3 January 1895 has M.'s notice (corrected 17 Dec 2026); 2 January not found
- [n/a] known-keys: no published key for Le Matin notices; the B. B. and L. 13 keys tried and do not fit
- [x] print: every printing checked against its facsimile; 20 Dec 2026 the doubtful groups re-checked on 2-7x enlargements of the full-resolution IIIF crops (Transcription doubts); no other edition known
- [x] key-rebuild: every cipher letter of the January pair has a value except the two slips (q, u); the new printings added three proposed values (c b, t g, u x); 20 Dec 2026 c b and t g moved into `key.tsv` (two words each, the standard already met more weakly by g f and b h), u x kept in `key_proposed.tsv`; decrypt, replay and `_validate.py` rerun (pass, z 6.5 on 538 letters)
- [x] retry: each hole tried against every key letter; only the single-letter corrections listed give French

## Maintainer decisions, 20 Dec 2026

- c = b and t = g moved from `key_proposed.tsv` into `key.tsv`. Each rests on two words (clea bien and cjsv bras;
  tjshe grâce and vfltae soigne), each word otherwise wholly from the key, each the only French fit, and each value
  injective (plain b and g had no cipher letter). `key.tsv` already holds g = f on one word (glepje fièvre; gfd is a
  hole) and b = h on one clean word (szofzjnbzl; jebz and nlrsanbe are slips, bezjezu a hole), so keeping two-word
  values out was the stricter standard applied unevenly. bien, bras, grâce, soigne now count as read.
- u = x stays proposed: one clean word (bezjezu), p?zu has a hidden letter, and printed u is a known slip in these
  notices (sufjee; u for a on 29 Nov). heureu[x] and v[e]u[x] stay holes.
- The 28 Nov text has 23 cipher groups (transcription and `cipher_words.txt`), not 24 as counted on 17 Dec; the total
  is 114. The two groups *a a* stay two holes, though they may be one word (*non*) with a letter dropped.
- The five slips stay holes: the key is rebuilt here, so the one-digit rule of README Conventions does not apply,
  even where a sibling shows the writer's spelling (19 Dec *Jehz* = reçu beside 13 Jan *jebz*).
- Every remaining hole has an outside blocker; the target stays "read in part" (not "open avenues").
