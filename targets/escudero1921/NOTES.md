# escudero1921: M. Escudero to P. H. Suárez (Félix Díaz), 13 October 1921 (CEHM-Carso DCXXI.3.247.2, Catalogue Lead #12918)

Status: **read in part** (`9` of `11` cipher words exact under repository `ñ/n` folding = **`81.8%`**, `8/11` = `72.7%` strictly distinguishing `J=ñ` from `K=n`; `0` transcription doubts; image-alone count equals main count).

Class since 1 Jan 2027: **read (at least 75% of the cipher words)**, by the thresholds of README Conventions; the counts are unchanged. Lines that cite the 95% bar are older.

- **Archive:** Centro de Estudios de Historia de México Carso (CEHM-Carso), Mexico City, Fondo DCXXI (Archivo de Félix Díaz), `DCXXI.3.247.2`, p. 1 (complete single-page typed letter, signed `Escudero`, stamped `OCT 22 ANS'D`).
- **Catalogue Lead:** First reading of bare letter `DCXXI.3.247.2` from open Catalogue Lead **`#12918`** (*"Félix Díaz papers: nine letters of 1921–22 with cipher groups and no reading seen, Not attempted"*).
- **Separate folder per key:** `targets/escudero1923` covers two 1923 letters using only Escudero's reversed letter alphabet (`W=a..A=w`, `9,8,7=x,y,z`), both accompanied by contemporary decipherment slips. `DCXXI.3.247.2` (1921) is **completely bare** (no glosses, no period slip) and employs a **composite homophonic system** interleaving Escudero's reversed letter alphabet with his **`A = 14` numbered alphabet** (`14=a..40=z`) inside the same letter and even inside single words (`H-18-F-S-7`, `W-36-O-W-U-O-I-K`, `L-W-G-C-O-J-14-E`, `23-29-33-S`). Under the one-folder-per-key convention, this composite system has its own folder (`escudero1921`), linked to `targets/escudero1923`.

[Transcription](transcription.txt) · [key](key.tsv) · [decryption](decryption.txt) · [reading](reading.md) · [English](translation.md) · [sources](sources.tsv) · [solver](derive_key.py) · [control](control.py)

## How the cipher works

Two 27-letter Spanish alphabets (`a b c d e f g h i j k l m n ñ o p q r s t u v w x y z`) interleaved freely as homophones:
1. **Reversed letter layer (`targets/escudero1923`):** `W=a, V=b, U=c, T=d, S=e, R=f, Q=g, P=h, O=i, Ñ=j, N=k, M=l, L=m, K=n, J=ñ, I=o, H=p, G=q, F=r, E=s, D=t, C=u, B=v, A=w, 9=x, 8=y, 7=z`.
2. **Ascending numbered layer (`A = 14`):** `14=a, 15=b, 16=c, 17=d, 18=e, 19=f, 20=g, 21=h, 22=i, 23=j, 24=k, 25=l, 26=m, 27=n, 28=ñ, 29=o, 30=p, 31=q, 32=r, 33=s, 34=t, 35=u, 36=v, 37=w, 38=x, 39=y, 40=z`.

As on many 1921 Mexican typewriters (compare the date `Obre.I3/92I` at the top of the sheet), capital `I` serves for the digit `1` in `14, 16, 17, 18`.

**Worked example (`p1.05`, p. 1, literal `W36OWUOIK`):**
`W 36 O W U O I K`
- `W` (letter layer) = **`a`**
- `36` (`A=14` layer) = **`v`**
- `O` = **`i`**, `W` = **`a`**, `U` = **`c`**, `O` = **`i`**, `I` = **`o`**, `K` = **`n`**
Result: **`aviacion`** (*"El llamado cuerpo de aviación, con sus cadetes, en número de 28 y sus máquinas voladoras..."*).

## What was happening

In October 1921, following disputes over President Obregón's oil export tax decree against foreign oil companies (the first half of `DCXXI.3.247.2` transcribes a Veracruz government lawyer's report on the embargo of the British company *El Águila* and its impending impact on Standard Oil), M. Escudero reports two confidential military matters to Félix Díaz ("Señor P. H. Suárez"):
1. He is awaiting Díaz's instructions regarding **Pineda** (General Alberto Pineda Ogarrio) and **Cástulo Pérez**, whose commissioners keep visiting him.
2. Despite poor health, he has brought the **Aviation Corps** (*cuerpo de aviación*), with its **28 cadets** (*cadetes*), its **flying machines** (*máquinas voladoras*), and remaining equipment, into full agreement with the Felicista cause through the agency of their **instructor**, **José Orta**, who pledges they will move whenever Díaz gives the order.

All historical facts above come directly from `DCXXI.3.247.2`.

## Verification and statistical controls

- **Non-circular ciphertext-only solver (`derive_key.py --check`):** Exhaustively searches all `270` composite `(direction ∈ {rev, fwd}, letter_shift ∈ 0..26, numeric_A ∈ 10..16)` hypotheses on the 11 bare words with `es-modern` 4-grams (zero cribs). Uniquely recovers `(rev, shift=0, A=14)` at `-2.4456` vs runner-up `(rev, shift=0, A=10)` at `-4.8097` (**margin `+2.3642`**).
- **Permutation control (`control.py`):** Real score `-2.4456` vs 5,000 random permutations of the 31 observed cipher symbols: mean `-8.6249`, sd `0.8882`, max `-5.6744`, **`z = 6.96`**, `p <= 0.00020` (`0/5,000` exceed).
- **Repository validation (`docs/_validate.py`):** `72` read tokens, `31` types (`2.32` tokens/type), score **`-2.526`**. Because two interleaved alphabets across one short letter yield `2.32` tokens/type, `docs/_validate.py` classifies the standalone token stream as `too short` (below its free-annealer threshold); the constrained composite search (`derive_key.py`) and 5,000-permutation control (`z = 6.96`) confirm the reading well beyond chance.
- **Deterministic replay (`decode.py --check` and `docs/_replay.py`):** Reproduces `decryption.txt` verbatim (`11` words, `72` tokens); `docs/_replay.py` reports **`9 of 11 cipher words exact (81.8%)`** (`8/11 = 72.7%` strictly before `ñ/n` folding on `maquiñas`), `2` marked omissions (`cast[u]lo`, `instru[c]tor`), **`0` unmarked**.

## Transcription doubts

- None (`0` doubtful signs). Verified on a full-resolution zoomed crop of the bottom half of `DCXXI.3.247.2.0001.jpg`. Image-alone count (`9/11` = `81.8%`, or `8/11` = `72.7%` without `ñ/n` folding) equals the main count.

## Remaining gaps

- Two single-letter typist omissions (`cast[u]lo` missing `C`=`u`, `instru[c]tor` missing `16`=`c`) and `J` (`ñ`) typed for `K` (`n`) in `maqui[n]as` (counted as exact under `docs/_replay.py` `ñ/n` folding) - blocker: no-key-material; plainly typed on the unique surviving sheet.

## Escalation

- [x] siblings: checked neighboring Fondo DCXXI folders and `targets/escudero1923`; `DCXXI.3.247.2` is a complete one-page bare letter with no duplicate copy or period slip online.
- [x] clear-pages: full single-page scan of `DCXXI.3.247.2` read to the signature `Escudero`; no marginal glosses or separate folio exist.
- [x] known-keys: combined Escudero's reversed letter layer (`targets/escudero1923`) with his `A=14` numeric layer, independently recovered zero-crib by `derive_key.py`.
- [x] print: checked repository `targets/`, `catalogue.json`, `research/leads.json`, and open PRs on 29 Dec 2026; no prior reading of `DCXXI.3.247.2` exists (HCPortal and Narváez 2019 not checked).
- [x] key-rebuild: exhaustive search over all 270 composite `(direction, letter_shift, A=10..16)` keys uniquely recovers the exact composite table (`margin +2.3642`, 5,000-perm `z = 6.96`).
- [x] retry: re-inspected zoomed crops of all 11 cipher words (`cast[u]lo`, `instru[c]tor`, `maqui[n]as`); every character is crisp on the typescript.
- [n/a] physical: the CEHM-Carso public scan is sharp and legible.

## Prior work

- Listed as part of open Catalogue Lead **`#12918`** by Brice Dudout (27 December 2026, `"Not attempted"`, `"No reading seen"`).
- The reversed letter layer alone was published in `targets/escudero1923` (PR #4621, `dudout`, noting prior listing in `research/hunt_2026-12-23/mexico5/held.json`), and `research/hunt_2026-12-23/mexico5/held.json` (lines 101–105) also noted Escudero's mixed `A=14` + reversed-letter system on four other glossed 1922–1923 letters (`4.385.2`, `6.583.1`, `8.793.2`, `10.972.2`). `DCXXI.3.247.2` (Oct 1921, Lead #12918) is bare, had no prior reading, and is read here for the first time. **Not checked:** HCPortal and Narváez (2019).

## Images

Public scan on CEHM-Carso's viewer (`visor.cehm.org.mx`, no login). The site footer reads "Todos los derechos reservados". Scan is linked in `sources.tsv` and not copied into the repository.

## Reproducing

```bash
python3 targets/escudero1921/decode.py --check
python3 targets/escudero1921/derive_key.py --check
python3 targets/escudero1921/control.py
python3 docs/_replay.py escudero1921 --check
```
