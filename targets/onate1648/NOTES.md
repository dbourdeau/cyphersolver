# Count of Oñate to Cardinal Albornoz, Naples, 29 August 1648 (catalogue 4136)

Read: 65 of 68 cipher words (95.6%; three rest on series values seen in no gloss, counted as holes), key recovered
from the contemporary marginal decipherments of other dispatches in the same archival unit. From issue #1477 by Craig Vander Galien (CraigVG), 8 Dec 2026; filed and reviewed here the
same day. Edition: https://github.com/CraigVG/onate-1648-4136-cipher (Zenodo 10.5281/zenodo.24965253, CC BY 4.0).

## Document

Archivo Histórico de la Nobleza (Toledo), OSUNA,CT.8,D.5(1-91), old item 44, PARES unit 3939460: docket frame 151,
letter frames 152-153 (seven cipher lines on 152, two on 153). Íñigo Vélez de Guevara, Count of Oñate, viceroy of
Naples, to Cardinal Gil de Albornoz, Spanish ambassador in Rome; signed "El Conde de Oñate", Naples, 29 August 1648.
PARES: https://pares.cultura.gob.es/ParesBusquedas20/catalogo/description/3939460 (images: catalogo/show/3939460).
Catalogue 4136, from the PARES Osuna sweep of 6 Dec 2026 (`research/sweep_2026-12-06_pares_osuna/`).

The clear opening thanks Albornoz for his letter of the 27th and regrets his ill health; the cipher passage
(4136.1-9) is on Orbetello; the clear continuation sends a copy of Colonel [?Vilconde]'s letter about Pontecorvo and
offers to raze the place, "tierra del Rey no de la Iglesia".

## Files

| file | what |
|---|---|
| `contributor_vandergalien/` | the contributor's edition as sent (transcription, unedited decryption, key with witnesses, word ledger, Spanish reading, English translation, doubts, sources; CC BY 4.0) |
| `ciphertext.txt` | the nine cipher lines with the clear prose removed (derived here; used for the measured length) |
| `key.tsv` | flat copy of `contributor_vandergalien/key.json` (sign, value) for the checkers |
| `replay.py`, `replay.tsv`, `replay.json` | key replay (`docs/_replay.py`) |
| `mk_validation.py`, `validation.tsv` | pairs for the statistical test (`docs/_validate.py`) |

The PARES images are not in the folder (they may not be republished); the page crop is cut from frame 152.

## The cipher and the key

A syllabic cipher with a small nomenclator: two-letter groups for syllables in series, usually with the consonant
changed and the vowel kept (ab ta, eb te, ib ti, ob to, ub tu), numbers for letters, syllables and words (11 n, 28 11 con,
65 que, 111 forma, 122 inconveniente, 153 orden, 168 qual), single letters, and drawn signs (joined rings armada,
underlined H Vuestra Eminencia, crossed m y, tailed 182 socorre, tailed 204 trata). An opening mark C+ and a
closing o-dash frame the passage and read as nothing.

It is **not** Brice Dudout's K2 of the Albornoz embassy (`targets/albornoz1648`), which reads the 20 October 1648
letter of the same correspondence (old item 83, catalogue 4139, now in that folder): here 11 = n and 65 = que, there 2 = n and
55 = que.

The key was rebuilt from the contemporary marginal decipherments of the July-August dispatches in the same unit,
including the glossed Coloma copy. The word signs and doubtful letters are tied to glossed occurrences in
`contributor_vandergalien/KEY_EVIDENCE.tsv` (47 rows): frame 68 *a Orbitelo no veo forma de podersele embiar*
(13, 1, 111), frame 76 *socorrer* (tailed 182 + crossed r), frame 108 *avisando* (72~ 11 ot) and *al Príncipe* (55
hoc), frame 84 *muchas* (dul~ 18), frame 101 *se puede hazer* (rol) and *como V.Em.a* (95 H_), frame 83 *inconv.tes*
(122 18), frames 68 and 45 *hecho* (looped ril), frame 10 *Don Juan y sin* (crossed m = y). Values not supported by a
witness were removed from the contributor's broader table (10, 60, 73, 107-, 144, 196, 198, rin, xil). The syllable
series (ab eb ib ob ub, at et it ot, ax ex ix ox, ap ep ip, al el ol il, ed id ad od, uc oc, em, and the numbers 25-54
in blocks of five) rest on the glossed examples cited in `key.json`, not on rows of the witness table. Four values
used have no glossed example: 47 = pi (marked "EXTRAPOLATED from the block pattern, not seen in the gloss"; the other
extrapolated numbers 32, 33, 36, 37, 39, 44 are not used), and ux = nu, up = vu, op = vo, which follow their series but
are not among its cited examples.

The target letter has no gloss and no clear copy, so the key was not fitted to the text it reads; but no test was
registered in advance either. The contributor's masked comparison with frame 77 was made after its
thumbnail had been seen, and values 61 and 184 were added afterwards; no blind accuracy is claimed and none is given
here.

## Reading

`contributor_vandergalien/reading_es.md` (cipher text in bold), `translation_en.md`. 68 cipher words, 65 read from
glossed values and three (capitan, nuestra, vuelvo) from series values seen in no gloss; the reading only joins the key's syllables into words (V.Em.a written for the key's *Vuestra Eminencia*,
counted as one word each time). Clear prose is not counted (README, 16 Nov 2026).

> Mientras no viniere nuestra armada, yo no veo forma de poder socorrer a Orvitelo; lo que en el interin se puede
> hazer es prevenir los inconvenientes que pueden suceder, como V.Em.a con su mucha prudencia lo ha hecho, avisando
> a Pedro de la Puente del tratado con aquel capitan, al qual espero habrá preso con la orden de V.Em.a. Y sin
> envargo yo se lo vuelvo a ordenar.

The clear prose is the contributor's provisional collation; [?Vilconde], [?vinamos] and the autograph valediction
are marked as doubtful there and do not enter the count.

## Integration review (8 Dec 2026)

- **Replay.** `key.json` applied mechanically to the nine cipher lines gives `decryption.txt` exactly (140 tokens, no
  unassigned sign; own script). `docs/_replay.py onate1648`: 138 of 138 units and 70 of 70 reading words exact (V.Em.a
  expanded), no unmarked difference.
- **Image.** The transcription of lines 4136.1-7 was compared with PARES frame 152 (979 x 1337 px, fetched 8 Dec
  2026): every group agrees as far as that resolution shows (the opening C+, the joined rings, the tailed 182 and 204,
  the underlined H, the looped ril after 30). Frame 153 (lines 8-9) was fetched but not compared group by group.
  The witnesses on the other frames were not re-opened.
- **Count.** 68 cipher words in the bold passage, none marked; `words.tsv` has 68 rows, all `sure`. Recounted after the
  claims review by the 19 Nov 2026 rule (a value inferred only from its series place is a hole): capitan (47),
  nuestra (ux) and vuelvo (up, op) are holes, **65 of 68 = 95.6%**; class read. The contributor counts 68 of 68.
- **Statistics.** `docs/_validate.py`: reading -1.972 per letter, random keys -2.979 (z 9.3), keys annealed onto
  shuffled ciphertext best -1.971 (mean -2.036): **weak**. 140 tokens over 71 types (1.97 tokens per type) is too
  little for the letter model to tell a syllabic nomenclator's reading from a fit; since the key comes from glosses
  in other letters and not from this text, the test's overfitting question does not bear on it, and the evidence is
  the witness table and the sense of the text.
- **Prior art.** Catalogue 4136 vetting (6 Dec 2026): DECODE, Cryptiana, Lasry, literature: nothing. The contributor
  searched the catalogue, issues and PRs on 7-8 Dec 2026. A clear copy elsewhere (Simancas, the Albornoz papers) or a
  printed text is not excluded.
- **Claim overlap.** cmerchant98 announced work on 4135, 4136 and 4137 in issue #1499 (8 Dec 2026, 12:03 UTC), after
  #1477 (05:38 UTC), and dropped 4136 the same day; the claims on 4135 and 4137 were recorded with
  `_check_catalogue.py --claim`.
- **Outcome method.** Key recovered based on adjacent plaintext (glosses of the time in the same file), extent
  complete (65 of 68).

## Submissions for catalogue 4135 and 4137 in the same key (issues #1504 and #1506, cmerchant98), pending filing

Charles Bartenbach V (cmerchant98, with Claude) sent on 8 Dec 2026 two results in this cipher. One key, one entry: when
filed they belong in this folder, beside 4136.

- **#1506, catalogue 4135** (Oñate to Secretary Pedro Coloma, Naples, 7 July 1648; copy sent to Albornoz; old item 12,
  PARES frames 35-38): transcription (two readers), line-by-line decryption (94% of 1,257 signs valued), key with a
  source for every value (the margins of five glossed letters in the unit fitted by an EM aligner, the syllable grid,
  CraigVG's 4136 key, the 4137 clear folio), Spanish reading and English translation; read in part, 545 of 595 words
  (91.6%) by the contributor's count. Tests reported: a held-out glossed letter (frames 67-70; key frozen by hash in a
  private repository, not in #1023) 54.4%/54.7% letter agreement against a best shuffled control of 13.8%; the 4137
  clear folio reproduced at 82.1% (best control 22.3%); 87 of 111 shared signs identical with CraigVG's key.
- **#1504, catalogue 4137** (Oñate to Philip IV, Naples, 29 Sept 1648; old item 64, frames 213, 218-222): the clear
  folio numbered 4 (frames 220-221), described in the catalogue as a separate paragraph, is the plaintext of the
  ciphered passage on frames 218-219 and 222, so 4137 has an existing decipherment in the same unit.
- **Checked here (8 Dec 2026), on the PARES images** (frames 36, 218 and 220 fetched from the public viewer at about
  1,050 x 1,350 px; not committed): the 4136 key of this folder applied by hand to the first two cipher lines of frame
  218 gives "[tac] o y do al go de que con orden de [f] s del señor don Juan so li ci ta va n de s ..." (13 = o, g = y,
  ot = do, 55 = al, oc = go, et = de, 65 = que, 28 11 = con, 153 = orden, 190 = señor, ot 11 17 15 ad = don Juan, ab = ta,
  ap = va), and frame 220 opens "Haviendo oydo algo de que con orden de ministros del S.r Don Juan solicitavan
  desatenciones, hazia la autor.d de mi govierno", and also has "el mio es tribunal superior". Frame 218 is headed
  "Copia" with "Haviendo" written under it, the clerk's cue to the clear text. The claim of #1504 holds as far as
  these lines go. Frame 36 (4135) has "190 ot 11 17 15 ad 65 ... 28" (señor don Juan que ... con) in its second line,
  the same system.
- **Not filed yet.** The issues' attachments (user-attachments files) answer 403 from the review environment, so
  the transcriptions, key, decryptions and readings were not seen and nothing of them is in this folder; the
  contributor was asked to put them in a public repository or gist. Until then the counts, page and outcome of
  this folder cover 4136 only, and catalogue entries 4135 and 4137 stay as they are (4137's status, "without an
  identified decipherment", is wrong by the check above and should be corrected when the work is filed).

## Remaining gaps

- capitan (4136.7), 47 = pi - blocker: no-key-material; extrapolated from the blocks of five, no glossed 47 cited; a
  glossed 47 elsewhere in the file would settle it
- nuestra (4136.1), ux = nu - blocker: no-key-material; series x -> n, cited examples ax ex ix ox only
- vuelvo (4136.8), up = vu and op = vo - blocker: no-key-material; series p -> v, cited examples ap ep ip only; op
  also faint on the image
- The clear prose's doubtful words ([?Vilconde], [?vinamos], the valediction) are outside the cipher count.

## Escalation

- [x] siblings: the glossed dispatches of the same unit (frames 10-139) are the key source
- [x] clear-pages: no clear copy of item 44 in the unit (sweep of 6 Dec 2026)
- [x] known-keys: Dudout's K1, K2, K2b (albornoz1648) do not fit
- [x] print: catalogue vetting and contributor's search, nothing
- [x] key-rebuild: done from the glosses
- [n/a] retry: the three holes need a glossed occurrence of 47, ux, up or op, not a new attempt on this text

## Transcription doubts

From the contributor's `TRANSCRIPTION_DOUBTS.md` (checked against the image, the decode and an independent Gemini
transcription); the review compared lines 4136.1-7 with frame 152 and found no disagreement.

- C+ (4136.1, opening) - read: delimiter, null; checked: image, decode, transcription; matches the framing marks on 108
- q / 8 (4136.1, between ix and re) - read: q = e; checked: image, decode, transcription; descending q as on 10 and 101
- swash r forms (several lines) - read: ra re ri ro ru; checked: image, decode, transcription; glossed series
- 11 (nine places) - read: n; checked: image, decode, transcription; 28 11 = con in the margins
- joined rings OO (4136.1) - read: armada; checked: image, decode, transcription; same shape glossed on 101 and 69
- 13, 111, tailed 182 (4136.2) - read: o, forma, socorre; checked: image, decode, transcription; frames 68 and 76
- ol / d (4136.2, .5, .8) - read: ol = lo; checked: image, decode, transcription; ol ol = Orvite-lo; lo que
- rol / ril (4136.3, .5) - read: hazer, hecho; checked: image, decode, transcription; 101 for rol; 68 and 45 for ril
- 122 (4136.4) - read: inconveniente (+ 18 = s); checked: image, decode, transcription; frame 83 margin inconv.tes
- 95, underlined H (4136.4, .8) - read: como, V.Em.a; checked: image, decode, transcription; margins of 101 and 102
- dul with wedge (4136.5) - read: mucha; checked: image, decode, transcription; frame 84 muchas
- tailed 72 (4136.5) - read: avisa; checked: image, decode, transcription; 72~ 11 ot = avisando on 108
- pointed crossed A (4136.6) - read: d; checked: image, decode, transcription; pondrá, vecindad on 33 and 102
- tailed 204 (4136.6) - read: trata; checked: image, decode, transcription; tratado on 86 and 102
- 55, 168 (4136.7) - read: al, qual; checked: image, decode, transcription; 108 and 57
- crossed m after H (4136.8) - read: y; checked: image, decode, transcription; frame 10, four places
- op / of (4136.8) - read: op = vo; checked: image, decode, transcription; faint; the series and vu-el-vo support op
- 153, 153~ (4136.8-9) - read: orden; checked: image, decode, transcription; 112 and 139; the trailing stroke on the second has no value shown
