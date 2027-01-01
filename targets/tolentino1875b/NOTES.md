# tolentino1875b: General Tolentino, Tepic, to the Minister of War, 21 September 1875

Status: read in part (Andrew Beling, with AI agents, 26 Dec 2026). 9 of 13 cipher words come straight from the key, from the image alone too. The other four have one wrong letter each and are certain in context; they stay holes. That is two holes more than the two that a text of this length may have. No person has checked the image.

1 January 2027: 3 more telegrams (issue #5895; 3 read), in the section "Three more telegrams, September 1875". All 4 texts of the folder: 3 read, 1 read in part; 78 of 90 cipher words (86.7%).

[Reading](reading.md) · [English](translation.md) · [output of the key](decryption.txt) · [key](key.tsv) · [word by word](words.tsv) · [letters](transcription.txt) · [second copy](transcription_second.txt)

> Impuesto hoy del telégrama del 14, repito el del seis. Por razones que espreso **por carta** que **sale mañana**, **[coronel]** y **[Parra]** solicita **[separación] del [veintitrés]**. Si gobierno no accedía su pretencion conviene **se llame a esa** por telégrafo. Tambien remito instancia del mismo. Todo lo demas marcha bien.

> Informed today of the telegram of the 14th, I repeat that of the 6th. For reasons that I explain **by letter** that **leaves tomorrow**, **[Colonel]** Y**[parra]** asks for **[separation] from the [twenty-third]**. If the Government did not grant his request, it is advisable that **he be called to that city** by telegraph. I also send the petition of the same man. Everything else goes well.

(Bold = in cipher. [ ] = mended.)

## The document

- Archivo Histórico de la Secretaría de la Defensa Nacional (AHSEDENA), exp. XI/481.4/10844, [PDF p. 30](https://memoricamexico.gob.mx/proveedores/direccion_general_de_archivo_e_historia/objetos/SEDENA_AH_XI_481_4_10844.pdf#page=30), on Memórica. The scan is linked, not copied. Memórica serves the file as an open PDF, with no account or order; its terms ask that the source be cited and bar commercial and political use, and its records for other files of the series give "Uso educativo no comercial" (the record for 10844 was not seen). Nothing was signed or clicked to agree.
- Clerk's copy on a form of the government telegraph, received in Mexico City on 22 September at 3.19 p.m. Signed "J. Tolentino", for F.
- Not in the catalogue.

## Why it was sent

On 6 September Tolentino had asked the same thing in another key. The Minister of War, Mejía, answered on the 14th that this key "se ha estraviado" (has been mislaid; one of our readers read the second letter as x, so the draft may have *extraviado*) and that Tolentino should repeat the telegram in the key that Tolentino had with the President. This is the repeat. The first telegram, the minister's draft and the story are in [tolentino1875](../tolentino1875/NOTES.md). The new key was therefore in the hands of President Lerdo de Tejada's office, and the telegram was presumably read there; no decipherment stands on the page.

## How the cipher works

One letter for one letter. *ll* is a letter of its own and stands for itself.

| plain | a | c | d | e | l | ll | m | n, ñ | o | p | r | s | t | i | v |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| cipher | o | r | d | s | a | ll | b | c | e | p | g | i | t | *x* | *l* |

The last two rest on the mended word *veintitrés* only. No counted word uses them. Plain l, m, n, o are cipher a, b, c, e: perhaps a trace of alphabetical order, too short to build on.

Example: `r o g t o` = c-a-r-t-a, *carta*.

## How it was found, and could it be an accident?

From the ciphertext, with the sense of the words; the key rests mainly on the repeat of 6 September. [control.py](control.py) repeats the search and the tests.

1. **Search.** 63 signs are few, but the word ends help. The best key of a free search gives *por*, *sale*, *del*, *se*, *a*, *esa* outright and near misses for the rest (*jarfa*, *tababa*, *jorvbel*, *separajfob*, *vegbfafres*). It has 9 of the 15 values of our key right (plain a, d, e, l, o, p, r, s, v), which give our value for 47 of 63 signs, and 6 wrong (c, t, m, n, i, ll). It scores -1.07, slightly better than our key itself (-1.08). On 60 shuffled copies, searched with the same effort (30 starts each), the best is -1.21 (mean -1.35, sd 0.07). The real text beats all of them, but only narrowly: about 1.9 sd above the best and 3.9 sd above the mean. So the search on its own is weak evidence. The other six values come from the sense of the words, and the repeat of 6 September confirms them (point 2): this key rests mainly on that repeat, and through it on the first key, which has wide evidence of its own (about 4.9 sd above the best of its shuffled copies). With 8 starts, as at first, the search no longer found the key once *coronel* was corrected to the letters as written; so the effort was raised, the same for the real and the shuffled letters.
2. **Parallel text.** Eight words can be set letter against letter with the words that the telegram of 6 September gives in its own key, with all the wrong letters of that copy left in. One single key satisfies 32 of 40 letters. With the letters shuffled 1,000 times it never satisfies more than 20. This is not independent of the first key, which is tested in its turn against this telegram; the first key also has evidence of its own (the clear words of this telegram, the print, `docs/_validate.py`; see [tolentino1875](../tolentino1875/NOTES.md)).

`docs/_validate.py` finds the text too short for a verdict (63 letters).

The two telegrams are set side by side, word by word, in [tolentino1875](../tolentino1875/NOTES.md).

## The mended words

| word | cipher | the key gives | what is wrong | support |
|---|---|---|---|---|
| coronel | reglcsa | corvnel | l for e; the letter as it stands is l (e is not among its possible shapes), written over another letter that cannot be made out | *coronel* exact on 6 September (`mbobekr`) |
| (Y)parra | goggo | rarra | g for p | *iparra* exact on 6 September; here the Y stands in clear, like the word "y" |
| separación | ispogortec | separacton | t for x | *senaracion* on 6 September, wrong in another place |
| veintitrés | lsxctotgsi | veintatres | o for x | the first telegram has the number pair 19, 16 here |

**Wrong letters.** In three of the four mended words the wrong letter stands where plain i (cipher x) or o is wanted; plain i has the letter the key gives in only one of its three places here. Whether these are slips in sending or in reading a handwritten draft is discussed, without a rule, in [tolentino1875](../tolentino1875/NOTES.md); a mended word stays a hole in the count.

## Transcription doubts

- *reglcsa*, fourth letter - read: l, written over another letter; a tall looped letter like this hand's l, with heavy ink at its foot. The first copy read l, the second r or l, corrected; neither saw e. The letter as it stands is l, and this hand's small e is not among its possible shapes; the letter it covers cannot be made out. So the word is a mend (l for e), not a doubtful sign; checked: image, decode, independent transcription.
- *lsxctotgsi*, third letter - read: x; s or z possible; checked: image, decode, independent transcription. The word is a hole in any case.
- *lsxctotgsi*, sixth letter - read: o; i possible, not x; checked: image, decode, independent transcription. The word is a hole in any case.
- *goggo*, first letter - read: g; q possible, not p; checked: image, decode, independent transcription. The word is a hole.

## What was checked

Models: the first copy, the key, the tests, the reading and this folder were made by Claude Opus 5.6 (Anthropic) on 26 Dec 2026; a second agent, also Claude Opus 5.6, copied the telegram from the image before it saw the first copy, the key or the reading ([transcription_second.txt](transcription_second.txt)). Another agent, Claude Opus 5.5, reviewed the folder cold and made the fixes that followed (*coronel* corrected to the letter as written, the control rerun with equal effort). A third agent, also Claude Opus 5.5, then checked the doubtful places on its own enlargements before it saw ours, and reran the control; its points were applied (the weakness of the free search stated, *estraviado* restored). These are AI checks; no person has checked the image.

## Three more telegrams, September 1875 (issue #5895)

Added on 1 January 2027 from issue #5895 (tox5tox5, with Claude, CC BY 4.0). [Reading](reading_5895.md) · [English](translation_5895.md) · [transcription](transcription_5895.txt) · [word by word](words_5895.tsv) · [check](decode_5895.py) · [new signs](key_5895.tsv)

The Ministry had a clear text of each. 30 of the 77 words come from these clear texts and not from the key. `g` and `q` have one shape in this hand; where the word needs *b* the sign is taken as `q`. The telegram of 21 September repeats that of 14 September in the mislaid key ([tolentino1875](../tolentino1875/NOTES.md)). The Ministry's copy of it has *evacuó Santiago*; the cipher has *atacó*, as the telegram of the 14th does. The same copy is wrong for *sierra*, *en*, *pueblos*, *yo*, *no*, *podré* and *batallón*, so these seven stay holes. *Ixcatón* stands in the cipher and in the copy; that Ixcatán is meant is an inference of the contributor. The table of [palacios1876](../palacios1876/NOTES.md) gives the nine letters that were missing here.

| page | from, to | place, date | clear text of the time | signs | cipher words | from the key | from the clear text | holes | state |
|---|---|---|---|---|---|---|---|---|---|
| [11134 pp. 94-95](https://memoricamexico.gob.mx/proveedores/direccion_general_de_archivo_e_historia/objetos/SEDENA_AH_XI_481_4_11134.pdf#page=94) | Gen. Francisco Tolentino to the Minister of War | Tepic, 21 September 1875 | p. 96, with errors | 232 | 34 | 18 | 9 | 7 | read |
| [11134 p. 101](https://memoricamexico.gob.mx/proveedores/direccion_general_de_archivo_e_historia/objetos/SEDENA_AH_XI_481_4_11134.pdf#page=101) | Gen. Francisco Tolentino to the Minister of War | Tepic, 24 September 1875 | on the sheet | 154 | 22 | 14 | 8 | 0 | read |
| [11134 p. 100](https://memoricamexico.gob.mx/proveedores/direccion_general_de_archivo_e_historia/objetos/SEDENA_AH_XI_481_4_11134.pdf#page=100) | unsigned, for Gen. Francisco Tolentino to the Minister of War | León, 29 September 1875 | on the sheet | 154 | 21 | 7 | 13 | 1 | read |

Together: 540 signs, 77 cipher words, 39 from the key, 30 more from a clear text of the time, 8 holes (69 of 77, 89.6%).

Words that the signs do not give exactly (in brackets what the key gives):

- 11134 pp. 94-95: *sierra* (scera) hole, *combinación* (continacion), *en* (ec) hole, *derrotado* (doerrotada), *Santiago* (yantiago), *tranquilidad* (traciquclidad), *pueblos* (puei) hole, *interior* (intircor), *yo* (in) hole, *no* (co) hole, *podré* (padre) hole, *veinticinco* (veintinco), *batallón* (navaquo) hole, *jefe* (cefe), *combinación* (conbinacion), *secciones* (yecciones)
- 11134 p. 101: *Rebelión* (remelion), *urgente* (qqcgente), *Estado* (octavo), *Rosario* (rcario), *por* (uxae), *Norte* (nbre), *sublevada* (yrlevadc), *proclama* (proclaman)
- 11134 p. 100: *Correo* (coruec), *venido* (venidc), *sierra* (yierra), *Méndez* (moeodes), *Rafael* (iearfel), *sofocar* (nfscar), *rebelión* (rlevelion), *consecuencias* (consecueocias), *mandando* (vogldalda), *Urge* (srge) hole, *también* (tanbien), *remita* (reaeof), *también* (tanbien), *recursos* (recursns)

Checks:

- The key was run over all the signs by script (decode_5895.py --check): the counts are in the table. A word with a wrong, missing or supplied letter is a hole, unless a clear text of the time gives it.
- The scans were not compared in the review; the transcription is the contributor's.
- No person has checked the images or the texts. The printed literature and DECODE were not searched for these telegrams.

Credit: tox5tox5, with Claude (Anthropic) (issue #5895): the copies, the readings and the translations. Images: AHSEDENA, Memórica México (linked, not copied).

## Remaining gaps

- **Four words with one wrong letter each** (*coronel*, *Parra*, *separación*, *veintitrés*) - blocker: needs-physical-access; the wrong letters stand on the only known copy. Tolentino's draft or the President's copy would settle them. We know of none online; the files searched are named in [tolentino1875](../tolentino1875/NOTES.md).

## Escalation

- [x] siblings: 6 and 14 September are in [tolentino1875](../tolentino1875/NOTES.md); this key does not read them.
- [x] clear-pages: pp. 27-31 have no decipherment.
- [x] known-keys: no other telegram in this key is known to us. The other Tolentino items in the catalogue are codes of 1877 and 1878 (11497, 11498, 11482) and a telegram of 3 June 1879 (11503) ending in the letter groups *joksgs, pljlxge, Gsgav*; this key gives *?a?ere pv?viro rerl?* for them, so it is not that key ([control.py](control.py)).
- [x] print: newspapers of 1875-1876 (Hemeroteca Nacional Digital de México) and web searches; nothing on Yparra's request. Details in [tolentino1875](../tolentino1875/NOTES.md).
- [x] key-rebuild: free search and shuffled controls (control.py); the search alone gives 9 of the 15 values, the sense and the repeat the rest.
- [x] retry: second copy from the image; the doubtful letters looked at again on an enlargement, twice (at the build and after the cold review).
