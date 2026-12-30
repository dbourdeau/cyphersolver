# Church Slavonic Simple-Litorea Colophon (`mineja1650`, ca. 1650)

## Summary

At the close of the February liturgical offices on **f. 134v** of **Biblioteka Narodowa (Warsaw), `Rps 12150 III`** (a ca. 1650 Ruthenian Cyrillic Menaion for February–May from the Greek Catholic Chapter Library of Przemyśl), a scribe added a short Church Slavonic colophon in **simple litorea (*litorea prosta* / литорея простая)**, accompanied below by a pale-ink ownership/scribal note of Simeon Zubcewicz and a second three-word enciphered trial line at the bottom edge.

- **Prior decipherment (honest credit; `already solved` / `read from existing decipherment`):** A later hand wrote the clear Church Slavonic reading (`Конецъ приѧлъ м(с)цъ февраль Слава Богу ам(и)нь`) directly above the main enciphered line and a faint gloss (`Конецъ приѧлъ мсцъ`) above the lower line. Biblioteka Narodowa catalogue record `b0000003048020` (citing Aleksander Naumow, *Rękopisy cerkiewnosłowiańskie w Polsce*, nr 616, s. 297, and Andrzej Kaszlej, 2011, s. 156) explicitly records the f. 134v ending as enciphered in *litorea prosta*. By the repository schema, this target is therefore recorded as **`outcome.class: "already solved"`** and **`outcome.method: "read from existing decipherment"`** (`first_break: false`). This package provides a public-domain IIIF transcription of both enciphered lines, mechanical `key.tsv` replay, statistical control, and English translation.
- **Measured result:** **`10 / 10` enciphered words exact (`100.0%`)**, **`48 / 48` cipher letters exact (`100.0%`)**, `0` holes, `0` unmarked differences (`docs/_replay.py`). Close inspection of 6x zoomed crops against clear text in the same hand on f. 134v confirms that **both** `F134V_L1` and `F134V_L2` literally read `Топед нмиѧкъ рдъ` (with two-stroke semi-uncial `к`, not `с`), decoding mechanically to **`Конец приѧтъ мцъ`** (standard Church Slavonic third-person singular aorist colophon formula *"Конец приѧтъ мцъ февраль"*, "the month of February reached its end"; the later cursive interlinear hand glosses `приѧтъ` with the l-participle `приѧлъ`), and `F134V_L1` word 4 literally ends in barless soft yer `ь` (`зешмась` → **`февраль`**).

## Source and archival custody

- **Repository:** National Library of Poland (Biblioteka Narodowa, Warsaw), call number **`Rps 12150 III`** (formerly Library of the Greek Catholic Chapter in Przemyśl; 427 leaves, 29.5 × 18.5 cm, Cyrillic script, Church Slavonic).
- **Digital facsimile:** Open Public Domain viewer on Polona (`https://polona.pl/preview/8403f006-8e09-4669-a71f-3c7fa5b35e6e`), folio `134v` (full-resolution IIIF scan `3591 × 5121` px; local raw copy archived with SHA-256 checksum; no images committed to the repository).
- **Catalogue record:** Biblioteka Narodowa MARC record `b0000003048020` (`https://data.bn.org.pl/api/institutions/bibs.json?id=b0000003048020`), citing Naumow nr 616 (s. 297), Kaszlej 1991 / 2011 (s. 156), and *Katalog druków* nr 260 (s. 221).

## How the cipher works

**Simple litorea (*litorea prosta*)** is the classic East Slavic / Church Slavonic manuscript cipher (*tainopis'*) documented across 14th–18th-century Cyrillic codices (Speransky 1929). Twenty Cyrillic consonants are arranged in two rows of ten and swapped reciprocally (an involution), while all vowels (`а, е, и, о, у/ꙋ, ѧ`) and yers (`ъ, ь`) stay unchanged:

| Row 1 | б | в | г | д | ж | з | к | л | м | н |
|---|---|---|---|---|---|---|---|---|---|---|
| Row 2 | щ | ш | ч | ц | х | ф | т | с | р | п |

**Worked line (`F134V_L1`, word by word):**

- `Топед` (with superscript *vynos* `д` above `пе`): `т→к`, `о→о`, `п→н`, `е→е`, `д→ц` → **`Конец`** ("end")
- `нмиѧкъ`: `н→п`, `м→р`, `и→и`, `ѧ→ѧ`, `к→т`, `ъ→ъ` → **`приѧтъ`** ("received / reached", 3rd sg. aorist)
- `рдъ` (under contraction *titlo*): `р→м`, `д→ц`, `ъ→ъ` → **`мцъ`** (standard Church Slavonic abbreviation for *мѣсяцъ*, "month")
- `зешмась`: `з→ф`, `е→е`, `ш→в`, `м→р`, `а→а`, `с→л`, `ь→ь` → **`февраль`** ("February")
- `лсаша`: `л→с`, `с→л`, `а→а`, `ш→в`, `а→а` → **`слава`** ("glory")
- `щочꙋ`: `щ→б`, `о→о`, `ч→г`, `ꙋ→у` → **`богу`** ("to God")
- `арип` (with superscript `п` under *titlo*): `а→а`, `р→м`, `и→и`, `п→н` → **`амин`** ("amen")

The lower trial line (`F134V_L2`), `Топед нмиѧкъ рдъ`, repeats the opening three-word formula **`Конец приѧтъ мцъ`** ("the month reached [its] end").

## What was happening

`Rps 12150 III` is a ca. 1650 Ruthenian liturgical Menaion (*Mineia*) containing daily Orthodox/Greek Catholic offices for 1 February through 30 May (including Teodosije Hilandarac's office for St. Simeon the Serb on ff. 59v–76v). Provenance notes recorded in the National Library of Poland catalogue trace the codex through the bookbinder and scribe **Simeon Zubcewicz** — whose clear-text note immediately beneath the main litorea line on f. 134v states *"А сию то грѣшный Симеонъ Зубцевичъ рукою своею сию книгу начерта"* ("And this book the sinful Simeon Zubcewicz traced out with his own hand") — to the parishes of **Biecz** and **Bircza** in the Carpathian foothills of the Przemyśl Eparchy (Polish–Lithuanian Commonwealth), before entering the Library of the Greek Catholic Chapter in Przemyśl and ultimately the National Library of Poland in Warsaw. Brief simple-litorea scribal colophons marking the close of a liturgical month or book were a widespread East Slavic monastic and parish scribal custom in the 16th and 17th centuries.

## Verification and controls

- **Mechanical decode (`decode.py --check`):** Reproduces `decryption.txt` identically (`2` lines, `10` words, `48` letters).
- **Key replay (`docs/_replay.py mineja1650 --check`):** `10 / 10` exact words (`100.0%`), `48 / 48` exact units (`100.0%`), `0` silent, `0` dropped, `0.0%` unmarked.
- **Null controls (`control.py`, 5,000 random 10-pair involutions over the 20 litorea consonants):**
  - Disjoint 40,391-letter external East Slavic bigram LM: `true = -2.8994`, `null = -3.7648 ± 0.2270`, **`z = 3.81`**, **`0 / 5,000`** (`p < 0.0002`).
  - Disjoint Church Slavonic liturgical text from f. 134v lines 1–21 above the colophon: `true = -2.9147`, `null = -3.2745 ± 0.1303`, **`z = 2.76`**, **`8 / 5,000`** (`p = 0.0016`).
- **AI verification note:** All transcriptions, key encoding, replay, and controls were produced and checked by AI agents; no human paleographer outside the project has audited this transcription.

## Transcription doubts

- `д` (`F134V_L1`, word 1 `Топед`) - read: superscript `д` (vynos) above `пе`; checked: image, decode; 6x zoomed crop of the 3591 x 5121 px Polona IIIF scan shows the superscript leg above `пе` matching the explicit superscript `д` in `F134V_L2` (`Топед`), decoding under simple litorea (`д->ц`) to `Конец`.
- `п` (`F134V_L1`, word 7 `арип`) - read: superscript `п` under curved titlo above `ри`; checked: image, decode; 6x zoomed crop shows the two-legged `п` beneath the titlo arc, decoding under simple litorea (`п->н`) to `амин`.
- `к` (`F134V_L1` and `F134V_L2`, word 2 `нмиѧкъ`) - read: `к` (not `с`); checked: image, decode; 6x zoomed crops show the scribe's standard two-stroke semi-uncial (*poluustav*) `к` (`|(`, a straight vertical left stem plus a detached curved right stroke — matching clear-text `ѧко`, `шипокъ`, `кто`, and `ѧзыка` on f. 134v, unlike the single crescent `с` in `зешмась` and `лсаша`), decoding mechanically (`к->т`) to the grammatical Church Slavonic 3rd sg. aorist `приѧтъ` in both lines even though the later cursive interlinear hand glosses it as `приѧлъ`.
- `^` and final yer on `рдъ`/`рдь` (`F134V_L1` and `F134V_L2`, word 3) - read: `рдъ` under wavy titlo; checked: image, decode; in `F134V_L1` a small triangular mark `^` sits between `д` and the wavy titlo (either a superscript *vynos* `л` → `с`, giving `рлдъ`/`рлдь` → `мсцъ`/`мсць` matching the interlinear `м(с)цъ`, or a pointed titlo accent), and the final yer in both `F134V_L1` and `F134V_L2` lacks the wide left-projecting top bar seen on `нмиѧкъ`'s hard yer `ъ`, resembling a barless `ь` shape (`рдь` → `мць`) alongside the standard Church Slavonic abbreviation `мцъ`.

## Remaining gaps

None in the enciphered text (`10 / 10` words and `48 / 48` letters read exact). Only the pale brown ink ownership note of Simeon Zubcewicz (clear text, not enciphered) has faint opening letters that do not affect the cipher reading.
