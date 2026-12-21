# kronauer1784 — Kronauer's Masonic album, OeNB Cod. Ser. n. 4832

Status: read (18 Dec 2026; earlier status line of 9 Dec: in progress, 72 of 85 words secure). fol. 28r: 84 of 85 words secure (0.988), one item with a hole (the year 5?85); a second transcription and a blind sheet (PR #2593) settled the 11 probable words and the surname (section "Second transcription"). The other cipher entries of the album are not read (fol. 31r and 78v short names; fol. 24r in the sibling `kronauer1784b`; fol. 37r and 37v are clear Latin and Greek, fol. 51r not yet located).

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
- No pre-registered held-out test: about 400 signs, the only text in this system in the album, and the key was built on the whole page. 75 words of continuous German lie far beyond the unicity distance of a simple substitution (about 30 letters). validation.tsv (418 tokens, 36 types, model de-1740s) is ready for docs/_validate.py; not run by the contributor (no numpy).
- Prior art: catalogue 2836 vetting (DECODE, Tomokiyo, Lasry, Nettl, Mozart documents) and this repository: no reading of the cipher entries.
- Earlier partial reading in print, found after our reading (20 Dec 2026, issue #2830, fauxnatty): F. Bernhart, "Kronauer's Liber Amicorum (1783-1792)", *Ars Quatuor Coronatorum* 69 (1956 proceedings, 1957 imprint), p. 115, entry "Page 23 s.". The folio match is secure: his entry sits between the French entry of 27 Nov 1791 and J. N. Richter's of 13 Oct 1784, as fol. 28r does, and he describes eight lines, a heading, a date line and a two-line signature, as on the OeNB image (canvas 64). He gives the sense of the heading ("The free man from my Republic") and the date line and signature ("Dreamed and sketched / Vienna, Oct., 5875. / by Paul Malvieux"), about 16 of our 85 words, and says the text is "eight lines descriptive of" the heading. He prints no text of the eight lines and no key. The body (69 words) is therefore first read here, and the method stays "key recovered from ciphertext-only"; the heading, date line and signature had a published reading of their sense. His year is 5785 in his prose ("the year 5785 is in mirror-writing") and 5875 in his printed dateline. He spells the surname Malvieux, where the cipher gives Malwieur: on the ÖNB image at 4x (1047 px is the maximum) the last sign of the surname has the shape of the album's r sign, not a distinct sign for x, so Malwieur stays the transcription and Malvieux is recorded as Bernhart's reading. He adds that "right at the end of the book the name Malvieux appears again, but without Christian name" (his "p. 62 r."). Checked on the AQC 69 PDF (quatuorcoronati.com; PDF p. 132 = printed p. 115) by the round-18 review, 20 Dec 2026.

The first reading's count was 72/85 secure, 11 probable and 2 unresolved; after the second transcription it is 84/85 (reading_f28r.md). The year field 1784 in the profile is taken from fol. 31r; fol. 28r reads Oct. 5?85, a Masonic year.

## Second transcription (PR #2593, 16-18 Dec 2026)

William L. L. Williams V, with the Duet agent (Anthropic Claude) and Claude (Anthropic Claude Opus 5.5, lead), made a second transcription of fol. 28r from the OeNB image (canvas index 64) and solved it (not certified independent: see the last item of this section). It was first filed as a separate folder, `targets/kronauer2836` (PR #2593), whose prior-art note said that no folder, claim or PR existed for catalogue 2836. That was wrong: this folder (merged 29 Nov, #733) and `kronauer1784b` were on main and in our branch's base, and our search missed them. The work is moved here at the maintainer's request (review of 17 Dec 2026).

- `transcription_f28r_pass2.txt`: the second transcription, written in this folder's codes (it was made with labels S01-S23; map: S01 E, S02 B, S03 C, S04 A, S05 U, S06 F, S07 G, S08 H, S09 J, S10 and S15 K, S11 L, S12 M, S13 N, S14 Q, S16 R, S17 S, S18 T, S19 O, S21 W, S22 Z/Y, S23 y; capitals as +; date digits D1, D3). It reached the same key; `key.json` is unchanged except for the two date digits D1 = 5 and D3 = 8.
- `decode_f28r_pass2.py` writes `decryption_f28r_pass2.txt` from it with key.json.
- `compare_f28r.md`: the two readings word by word. They differ in six places; the image and the blind sheet decide each (bekuem and beherscht were checked on the OeNB image at 4x on 18 Dec 2026).
- `williams_blindcheck_20261217/`: blind sheet KR, 37 questions on crops of fol. 28r with no expected reading shown; the answer key was hashed (SHA-256 73c80b9f...) and stored before the sheet was built; reader 1 (W. L. L. Williams V) answered blind: check item right, 31 of 35 scored items as expected; the four others were taken into the reading.
- `control_f28r.py` (`control_f28r_out.txt`): 84 of 84 words with key.json; 5000 random keys, mean 0.01, maximum 3.
- Where the two transcriptions differ, the reading follows the image; `transcription_f28r.txt` and `decryption_f28r.txt` are kept as the first reading filed them (its decryption has beherrscht and the unread places).
- What we had in view (asked by the maintainer, 17 Dec): both this folder and `kronauer1784b` were in the repository clone the Duet agent worked in, from 16 Dec 13:46 ET, before it claimed catalogue 2836 (19:03 ET) and read fol. 28r (about 19:15 ET). Its notes record no opening of either folder or of issue #1738, but file access times show tree-wide searches that read the files of `kronauer1784b` on 16 Dec at 16:18 and 16:50 ET, before the claim, and the files of this folder on 17 Dec at 20:00 ET, after both readings; what those searches printed is not recorded. Our gate searched by catalogue number only, which is why PR #2593 said no folder existed. So the second transcription cannot be certified independent of this folder. What does not depend on that: the blind sheet KR (its reader had seen no reading), the OeNB image checks of 18 Dec (bekuem, beherscht) and the random-key control.

## Other cipher entries in the album (not read)
- fol. 31r (25 Sep 1784): 'Hier liegt der Hund begraben … Seinem Freund und B.: gewidmet von' + a name of 5 + 7 square signs (pigpen family with inner strokes, not the dotted standard pigpen) + 'L.: M.: der ☐ …, K.K. Börse u. Wechsel Censal'.
- fol. 24r: three short vertical lines of angle, triangle, circle-dot, cross and division signs, beside a drawing of an obelisk. Read in part by Youngwoo Yoon (issue #1738, 10 Dec 2026), a different key: filed as the sibling `kronauer1784b`.
- fol. 37r, 51r (Epstein von Ankersberg's signature), 78v: not yet located among the canvases.

## Transcription doubts

- B (one sign for b and p, 17 places) - read: b or p as the word needs (Pallast, preist, Schoepfer, Tempel, Paul, gepraegt; Republick has both); checked: image, decode, transcription; both transcriptions give one sign, so no eye can separate them.
- O for v (Allvater, von) - read: v; checked: image, decode, transcription; the u sign stands for v as in German hands of the time (blind sheet KR item 32: a loop, not a plain stroke).
- K, 3rd sign of bekuem (line 2) - read: k; checked: image (OeNB, 4x, 18 Dec 2026), decode, transcription; the second transcription first read a q-like form; it is the lambda-like k of Kunst and Kinder. The writer has no q.
- R count in beherscht (line 5) - read: one r; checked: image (4x, 18 Dec 2026), decode, transcription; the first transcription has two.
- G, 5th sign of wenige (line 1) - read: g; checked: image, decode, transcription; the first transcription left it unread (a flourished 8 between t and g); the second gives the g sign.
- y, 4th sign of freye (heading) - read: y; checked: image, decode, transcription; blind sheet KR item 29: not the z of "zu".
- Z and Y (zur, zu, Gesetze, Herz, ganzes) - read: z; checked: image, decode, transcription; the first transcription separates a 5-like Y in zur/zu, the second did not; both give z.
- W, 4th sign of Malwieur (signature) - read: w; checked: image, decode, transcription; blind sheet KR items 24 (8 signs), 26 (= the W of Wien), 27 (differs from l). The first transcription read 9 signs (M…ll…ieur).
- 2nd digit of the year (date) - read: not read; checked: image, decode, transcription; blind sheet KR items 25, 33-36: 4 signs, 1st = 4th (5-like), 3rd = 8, 2nd a J-like or sideways-V sign.
- seinen (line 7) - read: seinen; checked: image, decode, transcription; pass B of the first reading and the second transcription read an s first; pass A read einen.

## Remaining gaps

- fol. 28r, the 2nd digit of the year 5?85 - blocker: illegible; a J-like or sideways-V sign that does not match a digit with certainty at 1047 px (blind sheet KR items 35-36); 5785 = 1785 if it is a 7. Bernhart (AQC 69, p. 115) prints both 5785 (prose) and 5875 (dateline), so his edition does not settle it either; his 5785 is a published reading in favour of 7
- fol. 28r, the signer Paul Malwieur - blocker: open-codes; the name is read (8 signs) but not identified; no member of the album's register matches it so far. Bernhart reads Malvieux and reports the name again, without forename, at his "p. 62 r." near the end of the album (not yet found on the OeNB images; see Escalation). Getty ULAN's engraver Paul Simon Jacob Malvieux is an unproved identification
- fol. 31r (25 Sep 1784), a name of 5 + 7 square signs - blocker: too-short; a pigpen-family key different from the title page's (that key gives "mrahr craccig")
- fol. 78v, a 5-sign pigpen signature - blocker: too-short; the title-page key gives "aqdhh"

## Escalation

- [x] siblings: fol. 24r read in part in the sibling `kronauer1784b` (another key); fol. 37r/37v are clear text; fol. 31r and 78v tried with the title-page pigpen key (fails); fol. 51r (named by the first reading) is not among the cipher places the OeNB catalogue lists (24r, 28r, 31r, 37r, 78v) and was not found as cipher in the second pass
- [n/a] clear-pages: no clear copy of the fol. 28r text is known in the album
- [n/a] known-keys: an invented alphabet of Georgian-looking letters; no key sheet is known
- [x] print: catalogue 2836 vetting (DECODE, Tomokiyo, Lasry, Nettl, Mozart documents) and this repository: no reading of the body. Bernhart, AQC 69 (1957), p. 115, gives the sense of the heading, date line and signature of fol. 28r but no text of the eight lines and no key (found 20 Dec 2026, issue #2830; see Method and checks)
- [ ] signer: find Bernhart's "p. 62 r." (the second Malvieux, near the end of the album) on the OeNB images and see whether the name is in clear there, with a forename or a date
- [x] key-rebuild: key built by word patterns, then confirmed by a blind second pass reaching the same key and text
- [x] retry: the probable and unresolved words retried against the image and a blind sheet (PR #2593, 17-18 Dec 2026); only the year's 2nd digit stays open
