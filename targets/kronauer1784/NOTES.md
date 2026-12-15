# kronauer1784 — Kronauer's Masonic album, OeNB Cod. Ser. n. 4832

Status: in progress (status line added 9 Dec 2026). fol. 28r: key recovered from the ciphertext; 72 of 85 words secure (0.847), 11 probable and 2 unresolved, so under the read bar. The other cipher entries of the album are not read (fol. 31r; fol. 24r read in part in the sibling `kronauer1784b`; fol. 37r, 51r, 78v not yet located).

Lead: catalogue 2836 (Daniel Bourdeau, OeNB deep sweep). Album ('Stammbuch für einen Freimaurer', Johann Georg Kronauer), Vienna 1783-91, II+82+1 leaves, 110 x 166 mm; contributors include Mozart (fol. 41r), Gemmingen, Born, Alxinger, Blumauer, Ratschky (Nettl 1957).

## Images
ONB IIIF manifest https://api.onb.ac.at/iiif/presentation/v3/manifest/1004802B (188 canvases, about 1050 px wide). Canvas index (0-based) 64 = fol. 28r; 56 = fol. 24r; 70 = fol. 31r; the member register = canvases 160-169 (written across the page). The manifest has no rights statement (attribution to the ONB only), so no image is copied here.

## fol. 28r — this target
A German text of 75 words with heading, place/date and signature, written in invented letters that look like Georgian Mkhedruli. The Georgian sound values are not used: it is a plain substitution.

Glyph inventory (codes of transcription_f28r.txt; '+X' = the enlarged capital form):
| code | shape | letter |
|---|---|---|
| U | small cup | e |
| J | short stroke curling left below the line | i |
| N | arch with hooked left foot | n |
| A | plain arch | d |
| R | small double loop (omega) | r |
| S | '3' with a descending loop | s |
| Z | '3' with a top flourish | z |
| Y | '5'-like | z (zur, zu) |
| H | plain figure 8 | h |
| T | figure 8 with a top-right flourish | t |
| E | schwa | a |
| O | small round o | u |
| Q | small loop with a tail | o |
| B | '6' | b and p |
| L | tall '(' | l |
| C | reversed c | c |
| K | lambda-like | k |
| G | cup with a long descending loop | g |
| M | cup with a short tail | m |
| V | tall round 0 | v |
| W | flat oval | w |
| F | looped l | f |
| y | like S | y (freye) |
| +D +E +N +P +M +K +G +F +T +R +S +W +Q | enlarged capitals | D A N P M K G F T R S W O |

Spelling: ä ö ü = ae oe ue; no q ('bekuem'); 'Pallast', 'Republick', 'Thun', 'freye'.

## Method and checks
- Pass A: transcription and hand solve by word patterns ('Kinder sind Kinder', 'Mutter ist Mutter', -er endings, 'sich', 'macht'), then the key read the whole page.
- Pass B, blind: a separate agent with only the image and crops, no hint on language or content, built its own glyph table and reached the same key and text. Differences: seinen/einen (line 7), gehöret/gehört (line 6), first word of the signature not read; arbitrated on the image as in reading_f28r.md.
- No pre-registered held-out test: about 400 signs, the only text in this system in the album, and the key was built on the whole page. 75 words of continuous German lie far beyond the unicity distance of a simple substitution (about 30 letters). validation.tsv (418 tokens, 37 types, model de-1740s) is ready for docs/_validate.py; not run by the contributor (no numpy).
- Prior art: catalogue 2836 vetting (DECODE, Tomokiyo, Lasry, Nettl, Mozart documents) and this repository: no reading of the cipher entries.

The coverage count in reading_f28r.md is 72/85 secure, 11 probable and 2 unresolved. The presumed word `wenige` has an unread sign in the raw decryption. The surname is unidentified. The year 1784 in the profile is taken from fol. 31r; fol. 28r reads Oct. 178?.

## Other cipher entries in the album (not read)
- fol. 31r (25 Sep 1784): 'Hier liegt der Hund begraben … Seinem Freund und B.: gewidmet von' + a name of 5 + 7 square signs (pigpen family with inner strokes, not the dotted standard pigpen) + 'L.: M.: der ☐ …, K.K. Börse u. Wechsel Censal'.
- fol. 24r: three short vertical lines of angle, triangle, circle-dot, cross and division signs, beside a drawing of an obelisk. Read in part by Youngwoo Yoon (issue #1738, 10 Dec 2026), a different key: filed as the sibling `kronauer1784b`.
- fol. 37r, 51r (Epstein von Ankersberg's signature), 78v: not yet located among the canvases.

## Remaining gaps

- fol. 28r, the signer's surname ('Paul M…ll…ieur', 9 signs) - blocker: open-codes; eight of nine letters are proposed from the transcription; the raw decryption does not recover the surname, and the signer remains unidentified (no search of the album's member register, canvases 160-169, is recorded)
- fol. 28r, the year 178? - blocker: illegible; digits disguised (7 turned, 8 plain); first and last signs alike
- fol. 28r, the fifth sign of weni?e - blocker: illegible; the reading proposes wenige; the sign, a flourished 8 between t and g, remains open in the raw decryption
- fol. 28r, the probable words not listed above (the page has 11 probable and 2 unresolved words in all) - blocker: not-attempted; a sign check of those places against the image has not been done after the arbitration of the two passes
- fol. 31r (square-sign name of 5 + 7 signs) - blocker: not-attempted; a separate entry in the album, not worked (fol. 24r is filed as the sibling `kronauer1784b`, issue #1738)
- fol. 37r, 51r, 78v - blocker: not-attempted; not yet located among the canvases

## Escalation

- [ ] siblings: the other cipher entries of the album (fol. 31r, 37r, 51r, 78v) are not worked; fol. 24r is read in part in the sibling `kronauer1784b` (another key)
- [n/a] clear-pages: no clear copy of the fol. 28r text is known in the album
- [n/a] known-keys: an invented alphabet of Georgian-looking letters; no key sheet is known
- [x] print: catalogue 2836 vetting (DECODE, Tomokiyo, Lasry, Nettl, Mozart documents) and this repository: no reading
- [x] key-rebuild: key built by word patterns, then confirmed by a blind second pass reaching the same key and text
- [ ] retry: the probable and unresolved words not yet retried against the image
