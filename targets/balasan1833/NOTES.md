# Physician Balasan's Medical & Colophon Cipher (Matenadaran MSS 3441 & 3609, 1833)

**Prior decipherment credited:** Tatevik Manukyan and Knar Harutyunyan (*Banber Matenadarani* 25, 2018, pp. 218–231) discovered this previously uncatalogued Armenian cipher alphabet in the Matenadaran manuscripts and published the MS 3609 f. 49b key sheet (p. 220) together with the Armenian reading of all 17 passages (pp. 221–226). Our package classifies the target honestly as `"already solved"` (`first_break: false`) and adds:

1. **Neutral visual sign-by-sign transcription (`cipher.txt`)** verified directly from the 19 native manuscript photograph plates embedded in the 2018 publication, followed by a blind paleographic second check on the raw plates without reference to the printed reading.
2. **Key-table and ink-level corrections:**
   - **Printed key-table typo (Manukyan & Harutyunyan 2018, p. 220):** The printed key lists `Ճ` twice (positions 19 and 25). Direct inspection of the f. 49b key sheet and the running text confirms position 19 (`b19`) is `ճ` (attested in `P12.L3` `կճակատանայ`) and position 25 (`b25`) is `չ` (attested in `աչքն`, `ոչ`, `չի`, etc.).
   - **Scribal abbreviations and ink details:** `P01.L2` writes overbarred `տ̄ր̄` (`տ[է]ր`, omitting `է`); `P03.L1–L2` wraps `ծու/խդալի` across the line break (parallel to `ծո/խդաս` in `P02.L1–L2`); `P04.L1` (`ջրման`), `P09.L2` (`կբռնեմք`), and `P10.L1` (`կմթնի`) contain superscribed scribal insertions (`ր`, `ռ`, `թ`); `P14.L4` writes `շ̄բթ̄նէ` with two separate overbars omitting both `ա`s (`շ[ա]բ[ա]թնէ`); and Passages 11, 12, 13, and 15 (MS 3609 ff. 50a–51a; Manukyan & Harutyunyan 2018, pp. 224–226) carry Armenian liturgical musical neumes (*khazer*) written above and below the cipher letters, disguising those four diagnostic entries as chant notation.
3. **Mechanical replay (`decode.py`, `replay.py`, `replay.tsv`, `replay.json`), deterministic key-sheet check (`derive_key.py`), and 20,000-trial permutation control (`control.py`)** on a bundled public-domain Classical Armenian reference corpus (`corpus_grabar.txt.gz`).
4. **First full English translation (`translation.md`)** of all 17 passages (the 2018 article provides only a one-paragraph English abstract).

*(A companion cipher from the same 2018 article — Ghunkianos Ashtaraketsi, Matenadaran MS 10853, 1786–1788 — uses a separate 40-sign alphabet and is packaged separately in `targets/ghunkianos1786/`.)*

---

## How the cipher works

Physician Balasan's system is a **39-sign monoalphabetic substitution cipher** covering the full Armenian alphabet from `Ա` to `Ֆ` (`b01`–`b39`, including enciphered `և` as `b37`). On Matenadaran MS 3609, f. 49b, Balasan wrote out the key sheet in **13 underlined triads** (six triads in row 1, six in row 2, one in row 3) in exact Armenian alphabetical order. Directly above every glyph he also wrote its corresponding **rod-and-dot (*syunaketagir*)** cipher equivalent, creating a dual-system key table.

Several glyphs stylize Armenian capital letters (`b19 = ճ`, `b22 = ն` shaped like `Հ`, `b28 = ռ`, `b29 = ս`, `b30 = վ`, `b32 = ր`, `b33 = ց`, `b34 = ւ`, `b36 = ք`), while `b01` (`ա`) and `b04` (`դ`) use vertical strokes with flanking dots reminiscent of *syunaketagir*. In running prose, Balasan normally draws a continuous horizontal underline beneath each word (joining occasional enclitics such as `այսէ`, `վախցածէ`, `աչքնկու`, `ղուվաթչի`, `կիակիէ` under one underline), marks abbreviations and Armenian cipher numerals with overbars (`^`), and leaves only the marginal section numbers `{Ա}`–`{ԺԲ}` and full stops `{:}` in plain Armenian. In four diagnostic entries (`P11`, `P12`, `P13`, `P15`), he replaces the continuous underlines with liturgical musical neumes (*khazer*) above and below the letters.

### Worked line (`P04.L1`, Matenadaran MS 3609, f. 49a)

| Cipher signs | Mechanical decode (`key.tsv`) | Armenian reading | English gloss |
|---|---|---|---|
| `b03 b11 b32` | `գիր` | `գիր` | charm / writing |
| `b27 b32 b20 b01 b22` | `ջրման` (`ր` superscribed) | `ջրման` | of fever (*ջերման*) |
| `b03 b32 b07` | `գրէ` | `գրէ` | write (imperative) |
| `b36 b09 b11 b22` | `քթին` | `քթին` | to the nose |
| `b14 b24 b34 b13` | `ծուխ` | `ծուխ` | smoke / fumigation |
| `b31 b24 b34 b32` | `տուր` | `տուր` | give (imperative) |
| `{:}` | `{:}` (plain Armenian stop) | `{:}` | . |

---

## What was happening

Both manuscripts are preserved in the Mesrop Mashtots Institute of Ancient Manuscripts (Matenadaran, Yerevan):

- **MS 3609** is a medical handbook (*Bzhshkaran*) copied in **1833** whose opening colophon on f. 1a identifies it as *"the book called [that] of Physician Balasan"* (*«...Գիրք, որ կոչի բժիշկ Բալասանի...»*; Manukyan & Harutyunyan 2018, p. 220, citing Eganyan, Zeytunyan & Antabyan, *Catalogue of Manuscripts of the Matenadaran*, vol. 1, Yerevan 1965, pp. 1013, 1049). No other manuscript by Physician Balasan is known to survive.
- **MS 3441** is a 17th-century miscellany in which Balasan entered a brief 19th-century acquisition colophon on f. 19a in the same cipher (`P01`: *"I acquired this book; may the Lord grant a hundredfold unto him"*).
- The 16 enciphered passages in MS 3609 (`P02`–`P17`, ff. 28a, 49a–51a) record traditional vernacular Eastern/Middle Armenian folk-medical and talismanic remedies: fumigation dosages for the *kashi azar* ailment (`P02`–`P03`), a nose-fumigation fever charm (`P04`), a knot-tying cotton-thread charm for binding fever (`P05`), and a twelve-entry diagnostic cycle (`P06`–`P17`, numbered `{Ա}` through `{ԺԲ}`) describing symptoms of fright (*վախցած*), fainting, headache, fever, and sleeplessness linked to specific days of the week. Concealing medical recipes and diagnostic charms in custom alphabets was a widespread practice among Armenian healers and scribes from the late medieval period through the 19th century.

---

## Verification, statistical control, and replay

- **Mechanical decoding (`python3 decode.py --check`):** **1,165 / 1,165 cipher signs (100.0%)** and **264 / 264 whole cipher words (100.0%, after joining 9 line-wraps)** decode cleanly with zero unknown glyphs; 21 unenciphered plain Armenian marginal numerals (`{Ա}`–`{ԺԲ}`) and punctuation marks (`{:}`) are excluded from cipher counts.
- **Key-sheet check (`python3 derive_key.py --check`):** Confirms all 39 unique signs in exact Armenian alphabetical order `Ա..Ֆ` across the 13 triads (`b19 = ճ`, `b25 = չ`), 38/39 signs attested in `cipher.txt` (`b39 = ֆ` attested on the f. 49b key sheet only), and `0 / 1,000` random permutations reaching the key's 4-gram score. *(Note: a zero-anchor blind simulated-annealing experiment on the 5th-century Agathangelos Classical Armenian LM recovers 6/38 signs / 36.2% of occurrences because Balasan's 19th-century vernacular indicative verb prefix `կ-` — 80 occurrences, nearly all word-initial — collides with Classical Armenian accusative prefix `զ-`.)*
- **Statistical permutation control (`python3 control.py`):** Scored against the bundled public-domain Classical Armenian (*Grabar*) character 4-gram LM (`corpus_grabar.txt.gz`, Agathangelos *Patmutiwn Hayots*, 1909 critical edition, 464,932 chars, 71,823 words, rebuildable via `build_corpus.py`, completely disjoint from Balasan):
  - Key score: **`-3.2031` nats/char** (`38` observed cipher signs).
  - 20,000 random 38-sign shuffles: median `-6.0850`, mean `-6.1011 +/- 0.3812`, best `-4.5105`, **`z = +7.60`, `0 / 20,000 >= key`**.
- **Replay (`docs/_replay.py balasan1833 --check`):** All **264** whole cipher words replay cleanly with **0 unmarked differences** and **0 dropped units** (`249 / 264 = 94.3%` exact letter-for-letter; `15 / 264` marked bracketed expansions for scribal overbarred abbreviations or omitted letters: `տ[է]ր`, `մ[ա]ս`, `կ[ա]մ` ×4, `բշ[ա]բ`, `կի[ր]ակիէ`, `զմ[ա]րմինն`, `կդ[ո]ղայ`, `վախց[ա]ծէ`, `շ[ա]բ[ա]թնէ`, `ամ[ենայն]`, `շ[ա]բ`, `եշ[ա]բ`).

---

## Transcription doubts

A blind paleographic second check was performed by a separate AI agent directly on the raw manuscript plates (the f. 49b key sheet and all 18 passage plates in Manukyan & Harutyunyan 2018, pp. 220–226) without consulting Manukyan & Harutyunyan's printed reading. That check caught and fixed five initial errors before packaging (`P07.L5` separate word `b38 b32 = օր` rather than joined `որ`; absent overbars on `P03.L2` word 4 `ա` and `P14.L1` `վախցծէ`; and exact two-bar overbar placement on `P09.L4` `բ̄շբ̄` and `P16.L3` `ե̄շբ̄`). Two minor visual caveats remain documented on the ink:

1. **`P01.L3` glyph 1 (`ուրապտին`, MS 3441 f. 19a):** Visually, the two slanted vertical strokes of `b24` (`ո`) are tied across the top and middle so the shape resembles `A` (`b06 = զ`) as much as ligatured `||` (`b24 = ո`). Armenian `ո+ւ` (`ու`) orthography settles `b24` (`ո`) unambiguously.
2. **`P14.L3` final glyph (`կդեղնի`, MS 3609 f. 50b):** The final `b11` (`ի`) is partly clipped at the right edge of the published photograph (Manukyan & Harutyunyan 2018, p. 225), though its vertical stem and loop start remain visible and the recurring verb `կդեղնի` (attested five times elsewhere in `P06`, `P07`, `P11`, `P15`) confirms it cleanly.

No person has compared these transcriptions or readings against the original manuscript plates.

---

## Remaining gaps

None. All 17 photographed cipher passages (1,165 cipher signs, 264 whole cipher words) are read 100%, with every abbreviation and omitted letter marked in brackets and zero unread holes.
