# aragon1677b558: a letter in a second cipher in the Aragón papers (BNE Mss/2043, f. 558r-v)

Status: already solved (68 of 69 cipher words with the clear copy beside). Key rebuilt from the clear copy of the time that stands on ff. 556r-556v of the same volume. **The text was already known in clear there**; new here are
the transcription of the leaf and the key. 49 of 69 cipher words are given by the key with each value supported at another place; 68 of 69 with the clear copy beside.

**The pair was found by Carlos Ortega** (coforfe, issue #5195, CC BY 4.0; lead 13143), who saw that f. 558r-v is not in the cipher S1 of `targets/aragon1676`
and that its opening stands in clear on f. 556r. Transcription, key and test by AI agents (Claude Opus 5.6, with two Sonnet copies) for Brice Dudout. No person has checked them.

## The document

Madrid, Biblioteca Nacional de España, Mss/2043 (olim G. 85; BDH bdh0000042925), f. 558r-v, one leaf, 38 lines, about half in cipher (188 signs read, four
of them at the edge of the fold; 56 different). Heading *Em.mo S.r*; it begins *Mi Señor y mi hermano* and speaks to *V. Em.ª*. No date, no signature on the leaf.

- **Who and when (inferred).** The volume holds the papers of Cardinal Pascual de Aragón and of Pedro Antonio de Aragón. A brother who writes to an Eminence
  would be Don Pedro writing to the cardinal. The King waits for Don Juan (*Señor Don Juan*: Don Juan José de Austria) and the Prior of the Escorial complains
  over the immunity of the Church: this fits the first weeks of 1677. Not proved by the leaf.
- **Clear copy**: ff. 556r-556v, line 14 (`clear_copy.txt`). It follows the letter almost word for word. It goes on to f. 557v; that part has no cipher beside it and is not copied here.
- **The leaf breaks off** at *se [qui]eta-*, with the lower part of f. 558v blank. It may be a sheet left unfinished (inferred).
- F. 559r, on the facing page, is in another cipher and is not part of this.

Images: BNE Digital viewer, images 559-562 (https://bnedigital.bne.es/bd/es/viewer?id=c2534ea7-8a02-47d4-bfb1-7e12fcc71fae&page=561), CC BY 4.0, "Biblioteca Nacional
de España". We worked from screenshots at 90 percent (a line of writing is about 20 pixels high), not from the full-size file. No image is in this folder.

## The cipher and its key (`key.tsv`)

Letters and syllables, with a few signs for whole words; clear words stand between the cipher passages.

- **Syllables: the letters round the vowel show the consonant, the vowel stands for itself.** `f-` = l (*fe* le, *fa* la, *fo* lo); `g-` = r (*gi* ri, *ga* ra, *go* ro);
  `t-c` = d (*tac tec tic toc tuc*); `ch-` = t (*cha che chi cho*); `x-` = v (*xa* va, *xi* vi); `-x` = n (*ax* na, *ex* ne, *ix* ni); `-p` = s (*ep* se, *ip* si, *up* su).
- **Numbers 28-32** = ma, me, mi, mo, mu.
- **Single letters**: `L` and `Y4` a, `p` and `18` e, `13` and `B` i, `s` o, `s-` j, `10` u; `n` c, `o` d, `2` f, `3` g, `q` l, `r` and `21` n, `c)` p, `9` r, `d-` s, `m` u/v.
- **Whole words**: `mor` rey, `163` nuncio, `20c)` señor, `##` que.

55 signs have a value: 30 sure (two different words, or a whole-word sign at two places), 18 probable (one word at two places, or one place but in its row, and `s-`), 7 seen once (`18 2 39 B m 4x 22`). `fep` is open.

**It is not S1.** With `aragon1676/key.tsv` it shares 18 sign names and with `medellin_key.tsv` 17; none has the same value. The design is of the same family (syllables written
with another consonant, runs of numbers for *ma … mu*), but `ga go gi` are *ra ro ri* here and *na/la, no/lo, ni/li* there, and *ma-mu* is 28-32 here and 31-35 there. We also set the
values beside every key table in `targets/` that shares five or more sign names: the best has 4 equal values of 21 (`ronquillo1645`: *m, ip, ep, up*). No table fits.

## Transcription

1. First copy of the signs from f. 558r-v, hashed before the alignment (`test/transcription_v1.txt`). **It was not blind to the subject**: the reader had been given a few pairs of cipher and clear
   (*El Rey … providencia*, 163 = Nuncio) and the end of the text beforehand.
2. Second copy by another AI reader, from crops of f. 558 only, by shape, without the clear copy or the first copy (`test/copy_B.txt`).
3. The clear copy was also copied twice (`clear_copy.txt`, `test/clear_copy_B.txt`), the second time by a reader who had not seen the cipher. Most of the differences are in words with no cipher
   beside them. The second reader left *S.Ex.a* (f. 556r, line 23) and *Sidonia* doubtful and read *[M]arq* for *Du(q)* in the margin note.

## The test (`test/`)

Training: f. 558r. Held out: f. 558v. **This is a test of consistency, not a blind prediction**: the reader had seen most of the alignment of both pages before the rule was written and hashed
(`PREREG.md`). The hashes were made on our machine; no notice was posted before the run. One run, 200 tables with the same values shuffled (seed 2043).

| measure | score | best shuffled | mean |
|---|---|---|---|
| M1: values of f. 558r on all of f. 558v (the criterion: 0.85, and 0.30 above the best control) | **0.761** | 0.369 | 0.214 |
| M2: only the passages where every sign has a value and none is lost | 0.946 | 0.471 | 0.226 |
| M3: the same as M1 with seven values foreseen from the rows (*fa cha che cho xi ex 28*) | 0.891 | 0.395 | 0.243 |

**M1 misses the criterion of 0.85: partial.** Of the 72 signs that can be seen on f. 558v, 61 have a value from f. 558r (26 of 33 different signs). Eighteen of the 30 passages are covered; 13 of them come out letter for letter.
The missing letters are mostly the seven new signs and the signs lost in the fold. M3 rests on the rows, which we had seen confirmed on f. 558v before the rule was written.

## An independent key by coforfe (#5412)

On the same day coforfe rebuilt the key from the same pair without having seen ours, and filed it later (issue #5412; files `f558_*` in https://github.com/coforfe/cartas-aragon-1675, CC BY 4.0).
Their copy was made at 245 and 420 percent, ours at 90. We compared the two by program, line by line:

- 189 signs in all: 182 are the same sign in both copies; two are the `s` of *hijo* and *Juan*, a sign of its own for them; five were missing in ours, four at the edge of the fold and one group after *con su*.
- 52 signs have a value in both tables, and **no value differs**. Theirs had values for two signs that we had left open, `4x` = h and `22` = o.
- Their test is stronger than ours: the table was closed on f. 558r and the reading of f. 558v saved before its clear text was opened; 72 of 76 signs agree (their figures; we have not run it again).

Taken over here after a look at our own images: `s-` = j, told apart from `s` = o (clear at *Juan*, v12; at *Juan*, r09, not settled); `##` at the end of v10, v13 and v14 (our images show the ends of two crossed strokes there) and `q` at
the end of v01; `4x` = h and `22` = o, one place each; and *podra* for *podia* in clear (v06). At v10 and v14 `##` stands for *qui*, not *que*. This takes the count by the key from 46 to 49 words (*el* v01, *Juan* v12, *que* v13); for *Juan* the
support of `s-` is *hijo*, where the clear copy was used. The files in `test/` are unchanged and were made before the comparison; `clear_copy.txt` is hashed there and keeps *podia*.
Not taken over: the group after *con su* (v14; coforfe has a doubtful `llo` as a cipher sign, we have *tto?* in clear), and *terna, avra, savra* for our *tenia, auia, sauia*, which our images do not decide.

## Counts

| count | words |
|---|---|
| by the key, each value supported at another place of the leaf | **49 of 69** (71.0%) |
| the same, with support in a different word | 38 of 69 (55.1%) |
| by the key or by the clear copy at the same place (rule given in #4889) | **68 of 69** (98.6%) |

Cipher words only; a word partly in clear (*con*migo, *representa*ron, *a*l) counts as one. *Señor* (v01) and *que* (v13) are wholly lost in the fold on the leaf and stand in the copy. In the copy *mante[..], R[..]* and *Vini[..]* are cut by the fold too;
the signs give the rest of those words. `python3 decode.py --count` makes the count again (`count.txt`). The state in `profile.json` follows the last line: a clear copy of the same letter gives the word (README, "Only sure words count as read").

## Transcription doubts

- `tuc` (r21) - read: tuc, both copies had tic; checked: image, decode; enlarged, it has the form of `tuc` in r18 and no accent. Changed when the clear copy (*Duque*) was already known
- `10` (r08, r10, v11, v12, v13) - read: 10, not lo or to; checked: image, decode, transcription; the first stroke is the 1 of 13; it gives u at all five places
- `20c)` (r09, v12) - read: one group; checked: image, decode, transcription; the second copy has two signs, 20 and c)
- `18` (r08) - read: 18?; checked: image, transcription; the second copy has 18 or `is`; seen once
- `9` (r06) - read: 9; checked: image, decode, transcription; the second copy doubted it
- `fep` (r18) - read: ?fep; checked: image, transcription; fep or feg, no value
- `22` (r22) - read: 22; checked: image, transcription; the second copy has n; coforfe also has 22
- `s` (r09) - read: s; checked: image; it stands for j at *Juan*, elsewhere for o; it may be `s-`, which has a straight bar on top (r22, v12)
- `39` (r14) - read: 39; checked: image, transcription; *me* is 29 at three other places

## Remaining gaps

- five places where signs are lost in the fold on f. 558v (lines 1, 2, 7, 11, 12) - blocker: needs-physical-access; a photograph with the volume opened wider
- `fep` - blocker: too-short; seen once
- seven values seen once (`18 2 39 B m 4x 22`), the `q` that stands for i at *hijo*, and the `s` of *Juan* (r09) - blocker: too-short; another letter in this cipher would settle them. The six pieces in other ciphers that Carlos Ortega counts in the volume were not compared
- `2` = f in *frailes* but e is wanted at *el* (v08) - blocker: workable; look at the full-size image
- the word in clear after *con su* (v14) - blocker: workable; look at the full-size image

## Files

`transcription.txt`, `key.tsv`, `decode.py`, `decryption.txt` (output of the key, unedited), `words.tsv` (alignment word by word), `count.txt`, `clear_copy.txt`, `reading.md`, `translation.md`; `test/` (first copy, second copies, rule, script, result, hashes).
