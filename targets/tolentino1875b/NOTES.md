# tolentino1875b: General Tolentino, Tepic, to the Minister of War, 21 September 1875

Status: read in part (Andrew Beling, with AI agents, 26 Dec 2026). 10 of 13 cipher words come straight from the key. The other three have one wrong letter each and are certain in context. That is one hole more than the two that a text of this length may have. No person has checked the image.

[Reading](reading.md) · [English](translation.md) · [output of the key](decryption.txt) · [key](key.tsv) · [word by word](words.tsv) · [letters](transcription.txt) · [second copy](transcription_second.txt)

> Impuesto hoy del telégrama del 14, repito el del seis. Por razones que espreso **por carta** que **sale mañana**, **coronel** y **[Parra]** solicita **[separación] del [veintitrés]**. Si gobierno no accedía su pretencion conviene **se llame a esa** por telégrafo. Tambien remito instancia del mismo. Todo lo demas marcha bien.

> Informed today of the telegram of the 14th, I repeat that of the 6th. For reasons that I explain **by letter** that **leaves tomorrow**, **Colonel** Y**[parra]** asks for **[separation] from the [twenty-third]**. If the Government did not grant his request, it is advisable that **he be called to that city** by telegraph. I also send the petition of the same man. Everything else goes well.

(Bold = in cipher. [ ] = mended.)

## The document

- Archivo Histórico de la Secretaría de la Defensa Nacional (AHSEDENA), exp. XI/481.4/10844, [PDF p. 30](https://memoricamexico.gob.mx/proveedores/direccion_general_de_archivo_e_historia/objetos/SEDENA_AH_XI_481_4_10844.pdf#page=30), on Memórica. The scan is linked, not copied.
- Clerk's copy on a form of the government telegraph, received in Mexico City on 22 September at 3.19 p.m. Signed "J. Tolentino", for F.
- Not in the catalogue.

## Why it was sent

On 6 September Tolentino had asked the same thing in another key. The Minister of War, Mejía, answered on the 14th that this key "se ha estraviado" (has been mislaid) and that Tolentino should repeat the telegram in the key that Tolentino had with the President. This is the repeat. The first telegram, the minister's draft and the story are in [tolentino1875](../tolentino1875/NOTES.md). The new key was therefore in the hands of President Lerdo de Tejada's office, and the telegram was presumably read there; no decipherment stands on the page.

## How the cipher works

One letter for one letter. *ll* is a letter of its own and stands for itself.

| plain | a | c | d | e | l | ll | m | n, ñ | o | p | r | s | t | i | v |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| cipher | o | r | d | s | a | ll | b | c | e | p | g | i | t | *x* | *l* |

The last two rest on the mended word *veintitrés* only. No counted word uses them. Plain l, m, n, o are cipher a, b, c, e: perhaps a trace of alphabetical order, too short to build on.

Example: `r e g e c s a` = c-o-r-o-n-e-l, *coronel*.

## How it was found, and could it be an accident?

From the ciphertext alone. [control.py](control.py) repeats it.

1. **Search.** 63 signs are few, but the word ends help. The best key of a free search gives *por*, *manana*, *a* outright and near misses for the rest (*caria*, *dase*, *corones*, *deparacion*, *tame a eda*): our value for 48 of 63 signs, score -0.98. On 60 shuffled copies the best is -1.22 (mean -1.41, sd 0.08).
2. **Parallel text.** Eight words can be set letter against letter with the words that the telegram of 6 September gives in its own key, with all the wrong letters of that copy left in. One single key satisfies 33 of 40 letters. With the letters shuffled 1,000 times it never satisfies more than 20.

`docs/_validate.py` finds the text too short for a verdict (63 letters).

The two telegrams are set side by side, word by word, in [tolentino1875](../tolentino1875/NOTES.md).

## The mended words

| word | cipher | the key gives | what is wrong | support |
|---|---|---|---|---|
| (Y)parra | goggo | rarra | g for p | *iparra* exact on 6 September; here the Y stands in clear, like the word "y" |
| separación | ispogortec | separacton | t for x | *senaracion* on 6 September, wrong in another place |
| veintitrés | lsxctotgsi | veintatres | o for x | the first telegram has the number pair 19, 16 here |

If *Parra* were accepted on the strength of the first telegram, two holes would be left and the telegram would pass as read. We keep the strict count.

## Transcription doubts

- *regecsa*, fourth letter - read: e; a tall letter written over another, e, l or r; only e gives a word (*coronel*), and e = o is fixed by *por*; checked: image, decode, independent transcription. Without this word the count is 9 of 13.
- *lsxctotgsi*, third letter - read: x; s or z possible; checked: image, decode, independent transcription. The word is a hole in any case.
- *lsxctotgsi*, sixth letter - read: o; i possible, not x; checked: image, decode, independent transcription. The word is a hole in any case.
- *goggo*, first letter - read: g; q possible, not p; checked: image, decode, independent transcription. The word is a hole.

## Remaining gaps

- **Three words with one wrong letter each** - blocker: needs-physical-access; the wrong letters stand on the only known copy. Tolentino's draft or the President's copy would settle them. We know of none online.

## Escalation

- [x] siblings: 6 and 14 September are in [tolentino1875](../tolentino1875/NOTES.md); this key does not read them.
- [x] clear-pages: pp. 27-31 have no decipherment.
- [x] known-keys: no other telegram in this key is known to us.
- [x] print: newspapers of 1875-1876 (Hemeroteca Nacional Digital de México) and web searches; nothing on Yparra's request. Details in [tolentino1875](../tolentino1875/NOTES.md).
- [x] key-rebuild: free search and shuffled controls (control.py).
- [x] retry: second copy from the image; the doubtful letters looked at again on an enlargement.
