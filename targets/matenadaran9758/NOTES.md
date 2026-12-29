# Matenadaran MS 9758, f. 12b (p. 16) — 1814 Armenian Alchemical Treatise in the "Albanian" (*Aghuanits*) Cipher

## Summary of result
First decipherment of the enciphered alchemical text photographed in A. Sh. Mnatsakanyan, *Lraber Hasarakakan Gitutyunneri* 1974, No. 2, p. 94 Fig. I (Mesrop Mashtots Institute of Ancient Manuscripts / Matenadaran, Yerevan, MS 9758, folio 12b = treatise page 16, copied November 1814).

- **Measured mechanical count (image alone, `cipher.txt` + `key.tsv` via `docs/_replay.py`):** **193 / 216** whole cipher words exact (**89.4%**; **719 / 768** cipher signs = **93.6%**; 0 silent, 0 dropped).
- **Count with context (2 single-glyph doubts settled uniquely by the independent key and sentence context):** **195 / 216** (**90.3%**): `զկար[մ]իր` ("red", L02–L03) and `կիր[ա]ցուր` ("calcine", L14).
- **Conservative lexically-confirmed count** (also setting aside 7 words whose glyphs are legible on the image but whose dialectal/alchemical form or grainy strokes warrant specialist verification: `մաստուէն`, `պւկնիւ`, `արծւի`, `լուասն`, `զճիւէն`, `զնշա`, `հալեսցի`): **186 / 216** (**86.1%**).
- **Prior reading status:** Mnatsakanyan (1974) explicitly introduced MS 9758 as an unpublished text, printed the list of plaintext Armenian subheadings (pp. 92–93), reproduced f. 12b as Fig. I (p. 94), and gave 8 isolated letter forms (Fig. II) and 7 sample words/abbreviations (Fig. III) on p. 96 while leaving the text itself unread ("Քիմիկոս մասնագետներին թողնելով № 9758 ձեռագրի ծածկագիր նյութի քննությունը"). A. G. Abrahamyan (*Patma-Banasirakan Handes* 1961, pp. 210–218; *Haykakan tsatskagrutyun* 1967/1978, not held locally in full) studied the broader *Aghuanits* / "medical" cipher family; no published decipherment of MS 9758 f. 12b has been located.
- **Ceiling:** The remaining 21 open holes (including 6 words wholly obliterated by two horizontal white printing/fold creases across L18–L19 and L27) cannot be closed from the 1974 black-and-white halftone journal plate; closing them requires a direct high-resolution color scan of Matenadaran MS 9758 f. 12b from the Matenadaran in Yerevan.

## What was happening
Matenadaran MS 9758 was copied in November 1814 (Armenian era ՌՄԿԳ = 1263 + 551 = 1814, during the catholicate of Yeprem I of Etchmiadzin) by Avetik Vardapet Baghishetsi (of Bitlis), also called Salanadzortsi, compiling older alchemical treatises ("սահմանեալ ի նախկին փիլիսոփայից", *drawn from earlier philosophers*). According to Mnatsakanyan (1974, p. 92 n. 7), the codex remained in Alashkert until 1914 and was acquired by the Matenadaran in 1958 in Leninakan from the Arapan family. Armenian craft guilds, physicians, and alchemists guarded trade secrets closely—a colophon cited by Mnatsakanyan (p. 91) warns that if the art were written plainly, everyone would learn it and render it worthless—so the operative text of MS 9758 was written in the so-called "Albanian" (*Aghuanits*) cryptographic alphabet while keeping its section titles in plain Armenian.

Treatise page 16 (folio 12b, counting from the start of the alchemical treatise on f. 5a) carries three practical metallurgical/alchemical procedures:
1. **End of Recipe 1 (L01–L08):** *Dealbatio sulphuris* (whitening sulfur). The operator boils sulfur (`կոկորդն`) in water until half remains, decants the red calcium-polysulfide liquor (`զկար[մ]իր ջուրն`), repeats boiling with quicklime (`կիր`) in water four times until the limewater no longer turns yellow (`որ այլ դեղնութիւն չի տայ ի կրի ջուրն`), dries it, imbues it with oil of sal ammoniac (`նշատրի իւղ`) and roasts it seven times, then seals the sulfur inside an empty eggshell (`հաւկթին միջն ի դատարկի`), lutes it with dough (`խմորով ծեփէ`), lets it dry, and heats it in an ash-bath (`մաղն`) for 12 hours (`ԺԲ̄ ժամ`).
2. **Complete Recipe 2 (L09–L19):** Making black mercuric sulfide (*ethiopis mineralis* / black cinnabar precursor). Taking 1 part of the treated sulfur and 2 parts mercury (`սնտիկ`), the operator layers half the sulfur at the bottom of a crucible (`փութայի տակն`), adds the quicksilver (`զճիւէն`), covers it with the remaining half of the sulfur on top (`ի վէ̄րն`), seals the vessel, and heats it in the ash-bath (`մաղման`) for 12 hours. Upon removal, the product resembles a black stone (`զինպս սև քար`). The operator then grinds/washes it in a mortar (`զհաւան`), imbues it seven times with "oil of the eagle" (`արծւի իւղ`, standard medieval alchemical *Deckname* for sal ammoniac oil), and roasts it again inside an eggshell.
3. **Start of Recipe 3 (L20–L27):** Headed in plain Armenian on L20–L21: `յաղաքս սպ[ի]տակացուցանել կոկորթին / և զառիկին :.` ("Concerning the whitening of sulfur and arsenic/orpiment"). The operator takes orpiment (`զզառիկ`) or sulfur (`զկոկորդն`), covers it with oil (`ձիթով`) until the oil rises above it (`մինչև ձէթն ի վ̄ր̄ գայցէ`), boils it for one day and one night over a low fire (`տիւ մի և գիշեր մի նուազ հրով`), strains off the oil (`քամեա զձէթն`), and repeats the process carefully (`բայց պատրաստ կաց`) so that the oil does not turn black (`զի ձէթն ոչ սև ասցի`), until all dissolves (`մինչև ամէն հալեսցի`).

## How the cipher works
The scribe writes Classical/Middle Armenian in a monoalphabetic graphic substitution cipher known in Armenian paleography as the "Albanian" (*Aghuanits*) cipher (`key.tsv`, 41 sign entries covering 35 enciphered letters plus plain `և` and numeral `Ա`):
- **Distinctive graphic signs:** Several signs derive from Caucasian Albanian or stylized Armenian minuscules: `s30` = vertical figure-8 (`տ`), `s21` = numeral-6 shape (`ն`), `s10` = crossed vertical stroke (`ի`), `s23` = circle with one dot underneath (`ո`), `s28` = circle with two dots above (`ս`), `s33` = circle with right-downward tail (`ւ`, forming `ու` = `s23 s33` and `իւ` = `s10 s33`).
- **Allographs:** As Mnatsakanyan documented in Fig. II.5–6, `դ` appears in three graphic variants (`s04a` T-bar, `s04b` upright loop, `s04c` curved descender) and `պ` in three variants (`s25a` hooked loop, `s25b` open bowl, `s25c` crossed loop).
- **Scribal conventions:** Word spaces are preserved; plain Armenian `և` ("and"), the recipe opener `℞ առ` ("Take"), and the rubric on L20–L21 are written in clear script; horizontal overbars (`^` in `cipher.txt`) mark Armenian numerals (`Ա̄`=1, `Բ̄`=2, `Դ̄`=4, `Է̄`=7, `ԺԲ̄`=12) and standard scribal abbreviations (`դ̄ր̄լ` = `դարձեալ`, `վ̄ր̄` = `վերայ`, `մ̄ջ̄` = `մէջ`).

### Worked line (Line 24)
Every glyph on L24 is crisp on the 1974 halftone image and decodes mechanically through `key.tsv`:

| Cipher signs | Mechanical decode | Gloss |
|---|---|---|
| `s36` | `և` | and |
| `s05 s34 s05 s01` | `եփեա` | boil (impv.) |
| `s30 s10 s33` | `տիւ` | day |
| `s19 s10` | `մի` | one |
| `s36` | `և` | and |
| `s03 s10 s22 s05 s31` | `գիշեր` | night |
| `s19 s10` | `մի` | one |
| `s21 s23 s33 s01 s06` | `նուազ` | low / gentle |
| `s15 s31 s23 s29` | `հրով` | with fire |
| `s36` | `և` | and |
| `s01 s25a s01` | `ապա` | then |

Result: `և եփեա տիւ մի և գիշեր մի նուազ հրով և ապա` ("and boil for one day and one night over a gentle fire, and then").

## Cryptanalytic derivation and statistical controls
1. **Published anchors vs newly recovered letters:** Mnatsakanyan 1974 Figs. II–III give graphic forms for 15 cipher letters (`ա բ դ ե ի կ ն ո պ ջ ր ս տ ց ւ`). The remaining **20 Classical Armenian letters** (`գ զ է թ ժ լ խ ծ հ ձ ղ ճ մ յ շ չ ռ վ փ ք`, 194 occurrences on f. 12b) were not given in Mnatsakanyan 1974 and were recovered cryptanalytically from the ciphertext.
2. **External reference corpus:** An independent 591,751-character Classical/Literary Armenian corpus (96,882 words; SHA-256 `4f143fb83c661df8530e94d67ada0f10c9f645c3607abc979e1ad51134a355bb`, kept outside the target folder) was assembled from Mathevosyan 1988 (*Hayeren dzeragreri hishatakaranner*, pp. 41–360) and two unrelated Armenian scholarly prose articles, with zero overlap with MS 9758 or Mnatsakanyan 1974.
3. **Blind key recovery (`derive_key.py`):** Holding only the 15 Mnatsakanyan Fig. II–III letters fixed (plus plain `և` and numeral `Ա`) and using zero alchemical cribs, simulated annealing over the external Armenian 4-gram + lexicon objective automatically recovers **12 of the 20 unknown sign types** (`մ է զ յ լ չ ղ վ ռ ժ խ ճ`) covering **146 / 194 = 75.3%** of all unmapped token occurrences. The remaining 8 low-frequency consonants form three local swap cycles (`հ`/`գ`, `թ`/`փ`/`ք`, `ձ`/`շ`/`ծ`) that resolve uniquely from standard Classical Armenian words and the inline heading (`գիշեր`, `հրով`, `դեղնութիւն`, `ձէթն`, `եփեա`, `քամեա`, `նշատրի`, `զգործն`).
4. **Permutation controls (`control.py` (`python3 control.py 20000 <external_armenian_corpus.txt>`) , 20,000 trials each):**
   - **Full 35-letter shuffle:** key **`-2.6231` nats/char** vs random median `-5.3225` (mean `-5.3063 ± 0.2917`, best `-4.1771`), **`z = +9.20`, `0 / 20,000` at or above key**.
   - **Strict partial shuffle (15 Mnatsakanyan letters held fixed, ONLY our 20 newly recovered letters shuffled):** key **`-2.6231` nats/char** vs random median `-3.3654` (mean `-3.3623 ± 0.0903`, best `-2.8929`), **`z = +8.19`, `0 / 20,000` at or above key**.
5. **Mechanical replay (`decode.py --check` and `replay.py`):** `decode.py --check` reproduces `decrypt.txt` byte-for-byte. `docs/_replay.py` reports **193 exact, 2 marked, 15 unread, 6 no-value** words (**0 silent, 0 dropped**; 719 exact, 9 unread, 40 no-value units, **0 silent, 0 dropped**).

## Transcription doubts
- **Context-settled single glyphs (2 words, marked `[...]` in `reading.txt`):**
  - `L02–L03` `զկար[մ]իր` ("red [water]"): L03 w1 glyph 1 is darkly blotted on the halftone (`?` in `cipher.txt`), visually consistent with `մ`/`դ`/`գ`; `զկարմիր ջուրն` ("the red water") is uniquely required by the surrounding limewater-boiling procedure.
  - `L14` `կիր[ա]ցուր` ("calcine"): L14 w9 glyph 4 is smudged between `ա` and `պ`; `կիրացուր` ("turn to lime / calcine") matches the suffix `-ցուր` and the limewater context.
- **Clear-glyph dialectal, abbreviated, or slightly grainy words (7 words, kept in `reading.txt` and counted separately in the conservative 186/216 figure):**
  - `L10` `զճիւէն` (glyph 2 `s18 = ճ` is a singleton, also recovered by blind SA; Ottoman-Armenian *civa* = quicksilver).
  - `L12` `մաստուէն` (ablative of *mastic* resin `մաստու` / `մաստիք`) and `պւկնիւ` (all 6 glyphs legible; likely dialectal/abbreviated instrumental of `պուկ`/`բուկ` = vessel neck/plug).
  - `L15–L16` `լուասն` (`լուա` "wash" + `-սն` or `-սի`, glyph 6 faint).
  - `L16` `արծւի` (`արծւի իւղ` = "oil of the eagle", medieval alchemical *Deckname* for sal ammoniac oil; glyph 3 `s13 = ծ` is slightly blurred).
  - `L22–L23` `զնշա` (before `ձիթով` "with oil"; likely `նուշ` -> `նշա ձիթով` "almond oil", or `զն[ա] շա[ղ]` "knead it").
  - `L27` `հալեսցի` (all 7 strokes match `հ-ա-լ-ե-ս-ց-ի` "dissolves/melts", though L27 is grainy near the lower border of the halftone plate).

## Remaining gaps
Every remaining open hole (21 of 216 whole cipher words) has a named outside blocker:
1. **Horizontal white printing/fold creases (`better-image`, 6 words):** L18 w6 (`կատ[..]րե[..]դ`), L19 w4–w7 (four consecutive words obliterated after `և բ̄ մաս`), and L27 w8 (word after `ի ձէթ`). A direct high-resolution color photograph of Matenadaran MS 9758 f. 12b from the Matenadaran in Yerevan is required.
2. **Halftone grain and blurred diacritics (`better-image`, 12 words):** L08 w5 (`[..]յ`), L08 w7 (`լ̄[..]`), L11 w9 (`[..]ուկնբայ`), L13 w2 (`[..]ոոսոաո` — five round `o`-like glyphs whose distinguishing dots above/below are lost in the halftone screen), L14 w4 (`??^`), L14 w6 (`հալ[..]`, glyph 4 ambiguous between `կ` and `է`), L14 w7 (`շ[..]ին`), L14 w8 (`կ[..]ցուր`), L17 w6 (`յաւա[..]ն`), L17 w7 (`աս[..]`), L19 w11 (`զան[..]ն`), L22 w7 (`[..]ուսի`). A direct high-resolution scan of f. 12b is required.
3. **Clear-glyph but lexically unconfirmed short words (`specialist-review`, 3 words):** L01 w2 (`աւ`, possibly scribal `առ`), L18 w1 (`անպ`), L23 w9 (`հրիս`, before `մ̄ջ̄` "inside"). A specialist in 18th–19th c. Bitlis Armenian alchemical vocabulary or a direct view of the surrounding folios in Yerevan is required.

## Files
- `cipher.txt` — neutral sign-by-sign transcription (`s01`–`s37`, 25 cipher lines, 216 whole cipher words, 768 signs).
- `key.tsv` — complete 41-entry sign key with visual descriptions and evidence basis.
- `decode.py` / `decrypt.txt` — mechanical sign-by-sign decoder (`python3 decode.py --check`).
- `derive_key.py` — independent non-circular blind simulated-annealing recovery of the 20 unpublished letters.
- `control.py` — 20,000-trial full and partial permutation controls on an external Classical/Literary Armenian 4-gram model.
- `reading.txt` / `translation.txt` — Classical/Middle Armenian reading and plain English translation.
- `replay.py` — `docs/_replay.py` mechanical replay adapter.
- `sources.tsv` — source URLs and manuscript citation.
- `profile.json` — structured target record.
