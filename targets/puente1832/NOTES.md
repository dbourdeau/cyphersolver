# Puente Nacional parte, 6 June 1832 (catalogue 1466)

Outcome: read, key recovered from the ciphertext alone. 131 of 133 enciphered words read (98.5%, strict count after the re-read of the scan 20 Dec 2026; 122 of 149, 81.9%, on the 1 Dec file; 124 of 149 was the 16 Nov count).
Status: read (two holes, both physically blocked on the single scan: faded ink, an ink blot).

CEHM-Carso, Fondo I-2 (Manuscritos de Luis Gutiérrez Cañedo), I-2.5.340.1: one page, 22 cipher lines and a dateline,
"Puente Nacional, 6 junio 1832, a las siete de la noche", unsigned (CEHM: "En clave", "Parte manuscrito").
Image: https://visor.cehm.org.mx/assets/docx/fondos/jzd/I-2/5/340/1/I-2.5.340.1.0001.jpg (1290x2278; curl needs
`Referer: https://www.cehm.org.mx/`; the older `/jzd/...` path in the catalogue 404s). The image is git-ignored
(`img/`); the crops used are described in the profile.

## System
Spanish, consonants written plain, vowels replaced by marks: a = dash, e = i, i = x, o = dot, u = u (see `decode.py`).
Found from word shapes alone (comunicacion = c.munxc-cx.n, recibido = ricxbxd., Jalapa = J-l-p-, cinco o seis dias =
cxnc. . sixs dx-s). The 9 Nov transcription read one real letter x (proximo = pr.Xxm., L17); the 20 Dec re-read gives privxini = previene there, so no real x is left on the page. The dateline is in clear; the signature after it uses the dash for a (Dur-n = Durán).
No key or decipherment is known; none was used.

## Files
`transcription.txt` (signs as read), `decode.py` + `decode_out.txt` (mechanical decode), `reading.txt` (sentences),
`translation.txt` (English), `fuzzy.py` (skeleton lookup against the Spanish corpora in `lang/`).

## Reading
A report to a general ("V.E."), signed Durán: the enclosed communication will tell V.E. that at daybreak tomorrow the section
that was to occupy Palo Gacho or La Laja was to leave; but since V.E.'s notes of the 2nd, received at this moment, show that
no movement has been made or is planned by that Division, the writer, in agreement with Sr. Rincón, has resolved to wait
for V.E. to order a combination of these forces with those leaving Jalapa, so as to act with decision; here and at La Laja
it is very hard to learn the enemy's movements for the retreat V.E. directs. He asks that a day be set on which they are
to be at La Laja, and soon, because there are supplies for five or six days only, and they are perishing.
(The reading before 20 Dec is in git history; the 16 Nov and 1 Dec sections below describe that older transcription.)

## Read share over cipher words only (16 Nov 2026)

Old figure 0.86 (127 of 147 words of `transcription.txt` without a [?]). Recounted by hand and with `v10_relabel.py` on
`reading.txt`: the 22 lines are all cipher; the dateline ("Puente Nacional, 6 de junio de 1832 ...") is in clear and is
now marked with angle brackets in the file (markup only, no word changed; entry declares `clear_markup` as ⟨⟩) so that it stays
out of both numerator and denominator. Holes by words, as `v10_relabel.py` counts them: 15 bare [?] (one word each; line 4 shows five), five part-words
(oc[?], c[?], pr[?], [?]s, and c[?]m[?], which has two holes) and four supplied letters (S[r], dificulta[d], d[a], r[ecurs]os) = 25 holes; "149 words" is v10's unit (read words plus hole count); **0.86 -> 0.832 (124 of 149)**.
The class stays read in part. Remaining gaps and Escalation unchanged.

## Key replay (1 Dec 2026)

`replay.py` lets `python docs/_replay.py puente1832` apply `decode.py`'s vowel-mask KEY (- a, i e, x i, . o; u and
the consonants as written; capital X a real x) to `transcription.txt` and compare the result with `reading.txt`. The
page is one run (the reading's sentences do not follow the 22 lines); V.E. is clear and kept as an anchor; the dateline
is left out on both sides. A [?] and a bracketed group of the transcription ([r], [-], [icurs]) are open; in the reading
[?] is a hole. Words are counted over the 132 cipher words that carry a value.

123 of 132 cipher words are exactly the key's output (93.2%); 4 differ with a mark, 5 fall in unread stretches, and 15
[?] signs are open; units 511 of 513 valued signs exact. Two differences had no mark: *impondrá a V.E.*, where the
cipher has no *a* after *xmp.ndr-*, and *r[ecurs]os*, whose first *r* the alignment puts in the bracket. Marks added in
`reading.txt`, no letter changed: impondr[á] [a] (the alignment takes the cipher's final *-* for the inserted *a*, so
the bracket covers both) and [recurs]os, with a header and a "## Reading" heading above the text (v2_score reads only
the body, so its word count stays 148). The replay now finds every difference marked. The two new holes take the
v10 count from 124 of 149 to 122 of 149 (0.819; read_share in the profile not yet re-run). The check is weak: only the
vowels are enciphered, so the consonants of the transcription are the plaintext's own letters, and the key was
recovered from this page.

## Second look at the scan (issue 2224, 15 Dec 2026)

Craig Vander Galien (with Gemini and OpenAI Codex as tools, all model work internal; he reports having reviewed the check himself, so it is an AI-assisted check, not counted as a second human reader) compared the heading, L1-22 and the dateline of the single sheet (1290 x 2278) with `transcription.txt` and the vowel key of `decode.py`. L1, L2, L6 and L13 agree with his reading (a possible dash under the L1 watermark aside). **His other readings were not checked against the scan here** (that was done on 20 Dec 2026, see above and below); they were recorded as proposals and doubtful. `transcription.txt`, `reading.txt`, the key and the count (124 of 149 cipher words, 83.2%) are unchanged.

- **L9-11.** *por esa Division, me he resuelto de acuerdo con el S. [R?]incon, a esperar que V.E. dicte una combinacion* for the reading's *por la direccion, sin [?] usted de acuerdo con el S[r] [?], con esperanza que V.E. dara una combinacion*. His grounds: a capital and three crosses in `Dxvxsx.n`, the short `mi` and `hi risuilt.`, a separate dash before `ispir-r` with no room for `nz-`. Applying `decode.py` to his signs gives exactly these words.
- **L14-15.** *pues* for `p.r`, *en Laja* for the unread sign, a dash closing `fxcult-`, and *saber el movimiento* (b, final r and a separate tall l) for *subito movimiento*.
- **L17.** `privxini` = *como V.E. previene* for *con V.E. proximo*: the single x is the ordinary i-sign and the final point is low, unlike the o-marks of `c.m.`. `decode.py` turns `privxini` into *previene*.
- **Smaller points.** L3-5 (*devia*, *ocuparia*, *a Palo Gacho o la Laja*), word breaks at L7-8, L11-12, L16-17 and L20-21, singular *se ha* on L8, the h of *emprehendido*, *sea pronto* and *y perecemos* on L18-22, and the tentative names *S. [R?]incon* and *[Duran?]* (signature after the equals sign). The dateline fades after *a*.

**Doubt on the literal x.** The System section says a written x and a real letter x look alike, with *proximo* = `pr.Xxm.` as the case. That L17 group is the only place the transcription reads a literal x (capital X). If his L17 reading holds, no literal x remains and the five vowel values stand unchanged; he asks that `pr.Xxm.` be withdrawn as evidence. It is **doubtful here, not withdrawn**: the scan has to be compared first. (20 Dec 2026: compared; his L17 reading holds and pr.Xxm. is withdrawn, see the re-read section.)

## Re-read of the scan (20 Dec 2026)

The page was re-read line by line from 2x-5x crops with the background-relative contrast (row-profile baselines at
y 317, 383, ... 1634; dateline 1692-1756). The old transcription had merged words across line ends and misread several
groups; most of the corrections are the readings Craig Vander Galien proposed on issue 2224 (15 Dec 2026), which hold on
the scan: *esa División, me he resuelto*, *el S. Rincón a esperar que V.E. dicte*, *pues*, *en Laja*, *se dificulta*
(no final d), *saber el*, *la retirada como V.E. previene*, *devía*, *ocuparía a Palo Gacho o la Laja*, *se ha*,
*emprehendido*, *sea pronto*, *perecemos*, and the signature *Durán*. Also read here: *movimien|to* (the L8 group
before *se ha* is the end of L7's word, not a separate hole), *mas c[omo] en [este] momento* (L4-5), *día en que de|vamos
estar en la Laja y que esto sea pronto* (L18-20, *devamos* = *debamos*), *recur|sos* whole, *con los que* and *l- l-j-*.

- **Rincón** is read from the letters (S. Rxn | c.n), not from a crib; he is not identified here.
- **La Laja / Laja** appears three times (L4 *la Laja*, L14 *en Laja*, L19 *en la Laja*); Palo Gacho and La Laja are
  taken to be places on the Veracruz-Jalapa road (not checked: no gazetteer was consulted). They are read from the letters.
- **No a after impondrá** (L1): the scan shows one dash after *ndr* and nothing under the CEHM watermark, so the reading
  follows the cipher (*impondrá V.E.*), with no supplied word.
- **Measured**: v10_relabel.py on the new reading.txt gives 140 words read and 2 holes = 140 of 142 (0.986); the strict count
  over enciphered words is 131 of 133 (0.985), see the maintainer decisions. Before this
  session the file measured 122 of 149 (0.819; the profile carried 124 of 149, 0.832). Key replay: 146 of 147 cipher
  words exact, every valued sign exact, result reproduces.

## Maintainer decisions, 20 Dec 2026

- **Craig Vander Galien's proposals** (issue 2224) were checked against the scan and adopted where they hold (all of the
  ones listed above). His credit entry in the profile is left exactly as recorded (role: verification); the page says
  his readings were checked and adopted.
- **c[omo]** (end of L4): *c.* is clear and then the ink fades to faint traces. Counted as a hole, with *como* supplied
  for the sense.
- **[este]** (L5): an ink blot covers the word between *en* and *momento*; strokes like *ist* show through. Counted as a
  hole, *este* supplied for the sense (the transcription has [?]).
- **saber el** (L15): read *s-bir il*, with the e-mark of *el* joined to the l. Counted as read; the alternative *súbito*
  of the old reading has no t-cross and no o-mark on the scan and is withdrawn.
- **ocuparía** (L3-4): the third sign of *.cu* is a closed loop that could be an o-like mark; only *u* gives a word with
  L4's *p-rx-*. Counted as read.
- **impondrá V.E.** with no *a*: the reading follows what is written (no supplied *a*, no hole).
- **Sentence-end points** after *privxini* (L17) and *cim.s* (L22) are punctuation, low on the line, not o-marks; left
  out of the transcription.
- **The signature *Dur-n*** sits in the clear dateline line, which stays out of the count as before (no gain taken from
  it).
- **Strict count (claims review, coordinator's decision)**: v10's word regex splits each of the four plain *V.E.* into
  two words and counts *S.*; these abbreviations are written in clear and, by the 16 Nov rule, clear words stay out of
  both sides. Recounted here over enciphered words: reading.txt has 133 words once V.E. and S. are removed, and the
  transcription agrees (148 groups, 9 joined across line ends = 139 words, less the 5 clear abbreviations, less *p.r qui*
  written as one word *porque* = 133). 131 read, 2 holes: **131 of 133 (0.985)**. The figure used everywhere is this one.
- **149 -> 133**: the old 149 was 124 read words plus 25 holes of the old reading; the denominator changed because the old
  holes were replaced by different numbers of words (and, now, because the clear V.E. and S. are left out).
- **Class**: 98.5% measured, the two holes blocked from outside (faded ink, a blot, a single scan): class **read**. The
  setting in the 1832 civil war remains the editor's inference; the sender Durán and Sr. Rincón are not identified.

## Transcription doubts
- .cu (L3 end) - read: ocu|paría; checked: image (5x crop), decode; the third sign is a closed loop, u read because only ocu + p-rx- gives a word
- c.[?] (L4 end) - read: c[omo], a hole; checked: image (4x, background-relative contrast), decode; ink fades to traces after c.
- [?] (L5, second word) - read: [este], a hole; checked: image (4x), decode (the sign is open, so the decode gives [?]); an ink blot, strokes like ist show through
- mi (L9 end) - read: me; checked: image (3x), decode; m with a lead-in loop, then the e-mark
- Rxn|c.n (L10-11) - read: Rincón; checked: image, decode; capital R, the name runs over the line end
- s-bir il (L15) - read: saber el; checked: image (5x), decode; b, i, r, then a heavy short stroke joined to a tall l; no t-cross or o-mark for the old subito
- privxini (L17) - read: previene; checked: image, decode, Craig Vander Galien's AI-assisted reading (issue 2224); single x is the i-mark, the final point is a low full stop
- piri|cim.s (L21-22) - read: pere|cemos; checked: image (3x), decode; the last sign of L21 is a heavy short stroke (e-mark), not an o-dot
- Dur-n (signature, clear dateline line) - read: Durán; checked: image (2x), decode (decode.py "Dur-n" gives Duran); outside the count

## Remaining gaps
- end of line 4, *c[omo]* - blocker: illegible (the ink fades after c.; single scan)
- line 5, the word under the ink blot (*en [este] momento*) - blocker: illegible (ink blot; single scan)

## Escalation
- [x] siblings: CEHM 33468-33472 opened 9 Nov (I-2.5.339.1 and I-2.5.341.1, Facio, 15 June 1832, clear); on 20 Dec the legajo neighbours I-2.5.333.1 and 335.1-347.1 fetched: all clear documents, no second cipher parte
- [x] clear-pages: none; the neighbours are clear letters and receipts
- [n/a] known-keys: no keys are known for Mexican 1832 military correspondence (Narvaez's cases are 1860 and later)
- [x] print: web searches on 9 Nov and 20 Dec (Plan of Veracruz 1832, Puente Nacional, Palo Gacho, Rincón, Facio, Calderón): no printed parte or account of these days found; Bustamante's Cuadro histórico and the 1832 newspapers not reached; names are read from the letters, not cribbed
- [n/a] key-rebuild: the key is a five-vowel substitution already fixed; nothing to anneal
- [x] retry: 20 Dec, every line re-read at 2x-5x; all but two words read (above)

## Next
A higher-resolution image could settle c[omo] and the blotted word; identifying Durán and Sr. Rincón (government or
rebel officers on the Veracruz-Jalapa road, June 1832) would place the report; a Spanish reader's review.
