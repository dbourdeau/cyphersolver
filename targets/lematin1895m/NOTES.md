# Le Matin, Petite correspondance, the "M." notices of 13 and 19 January 1895 (catalogue 9646-9647)

Status: read in part (14 Dec 2026): 46 of 51 cipher words read from the key unchanged (0.902, strict count of the read bar); the other 5 read after a marked one-letter correction of the print. Key recovered from ciphertext-only; key state: recovered (mixed substitution, `key.tsv`).

Two notices in the *Petite correspondance* column of *Le Matin* (Paris), page 4: catalogue 9646 (13 January 1895,
headed "M. M.") and 9647 (19 January 1895, headed "M."). Both are almost wholly in cipher, with day numbers in clear,
and both use one key, so they are one target (writeup skill, "One key, one entry"). The writer is a man ("Je suis
toujours tout à toi", masculine *tout*) writing to a woman (*adorée*).

## Sources

BnF Europeana OCR export (`.archive850/le_matin.zip`, `1895/<date>/<date>.metadata.fulltext.json`,
`contentAsText[3]`) to find the notices; Gallica facsimiles, page 4 (`f4`), through `openapi.bnf.fr` IIIF for the
transcription: 13 Jan `bpt6k556120v` (crop `pct:2,84,19,5`), 19 Jan `bpt6k5561264` (column 1, about 84% down).
Crops are in `img/` (git-ignored). Each notice was found by OCR-matching strips of the page (easyocr).

## Text and reading

`transcription.txt` (as printed), `cipher_words.txt` (the cipher groups), `texts/<date>.cipher.txt` (letters, for
the length counts), `decryption.txt` (key output), `reading.md`, `translation.md`.

- 13 Jan: *M. M. J'ai re[ç]u tes 2 lettes et écrit dans numéro du 2 janvier. J'attendais moi-même nouvelle lette
  avec fièvre. Je suis toujours tout à toi, a[d]orée.*
- 19 Jan: *M. Es-tu malade ? As-tu lu nu[m]éros 3 et 13 janvier et lette de lundi au Président ? Je lui écris encore
  aujourd'hui. J'irai diman[c]he te vo[i]r. Je t'aime.*

Counts (measured): 51 cipher groups (25 + 26), 219 letters (110 + 109); 46 groups read from the key as printed,
5 only after a one-letter correction of the print (holes under the read bar, since the key was rebuilt here).
Per notice: 13 Jan 23 of 25 (two holes, read under the short-text floor), 19 Jan 23 of 26 (three holes, read in
part). Key replay (`docs/_replay.py`): reproduces, every difference marked; five letters differ from the key output (one per
corrected word), so 214 of 219 are its output unchanged (the replay's own count, 216, leaves out the two letters
with no key value, u and q).

## System and key

Simple substitution with a mixed alphabet, whole words, word division kept, apostrophes dropped (*Osl* = J'ai,
*Oekzl* = Je lui), numbers in clear. Cipher -> plain (`key.tsv`): a n, b h, d p, e e, f o, g f, h c, j r, k l, l i,
n d, o j, p v, r m, s a, v s, x u, y t, z u. Plain u has two cipher letters: x on 13 Jan (and z once, *jebz*),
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
- `docs/_validate.py`: 217 letters with a key value, fr-modern, reading -2.19 per letter, random keys -6.616
  (z 6.9); verdict pass (recorded in `profile.json`).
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

The OCR export reads 3 and 13 as "1" and "18", *osaplej* (19 Jan) as "osaplei", *ljsl* as "Jjsl", *axrejf* as
"axreif", *keyye* (13 Jan) as "keyve", *eahfje* as "eahïje"; the facsimiles settle each.

## Context

The 19 January notice is followed, in the next paragraph of the column, by an unsigned notice in clear: *Pas
dimanche. Pas sûr non plus le 27. Punition. M'ennuie à mourir. Que devenez-vous ? Ecrire. Pense à vous.* It answers
nothing in M.'s text for certain and is not counted. Who "the President" is, and which issues "numéro du 2 janvier"
and "numéros 3 et 13 janvier" mean, is not known: Le Matin of 2 and 3 January 1895 has no Petite correspondance on
page 4 (OCR export, and the 3 Jan facsimile around Mariages / Annonces légales), so the numbers may be of another
paper. Not checked further.

## Prior art

Catalogue vetting (13 Dec 2026): no DECODE, Cryptiana, Lasry, HistoCrypt or Cryptologia match. Web searches (14 Dec
2026) for *osaplej*, *yfxofxjv* and for ciphered notices in Le Matin found nothing. The Figaro Petite Correspondance
database covers another paper. No earlier reading is known.

## Remaining gaps

- jebz, sufjee, azkejfv, nlrsanbe, pfqj (5 groups) - blocker: needs-physical-access; read only after a one-letter correction of the print; the Gallica print is the only witness online, and only the copy handed to the paper could settle the compositor's slips.
Not cipher: M. M. / M. and the "Président" are not identified.

## Escalation

- [x] siblings: every Petite correspondance section of Le Matin 1893-1897 in the OCR export decoded with this key: no other notice
- [x] clear-pages: the clear numbers and days fix *janvier*; the issues of 2 and 3 January 1895 checked for the notices cited (none on page 4)
- [n/a] known-keys: no published key for Le Matin notices; the B. B. and L. 13 keys tried and do not fit
- [x] print: both notices checked against their facsimiles; no other edition known
- [n/a] key-rebuild: every cipher letter used has a value except the two slips (q, u)
- [x] retry: each hole tried against every key letter; only the single-letter corrections listed give French
