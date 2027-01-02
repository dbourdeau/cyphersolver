# Deputies in the Field at Zutphen to the Deputies in Maastricht, 9/19 May 1672

**Status: already solved (contemporary marginal clear text accompanies both copies); polyalphabetic cipher-disk key recovered and verified.** 59 of 64 cipher words (92.2%) decode strictly from the reconstructed 24-letter three-ring cipher disk (*Circul van t' alphabet*) and 26 nomenclator codes; five words carry shared encipherer/copyist slips across both witnesses. **No first reading is claimed:** this folder recovers the previously undocumented Rampjaar 1672 polyalphabetic cipher disk, transcribes both witnesses, and records the field deputies' remarkable contemporary cryptanalytic warning.

Contributed by **Andrew Beling (ajbeling)** with AI agents, 29 December 2026.

## Sources

- **Witness A (secret military register):** Nationaal Archief, The Hague, Staten-Generaal (**NL-HaNA 1.01.02**), **inv. 4573**, scans **0627–0628** (p. 538).
- **Witness B (secret resolution minutes):** **NL-HaNA 1.01.02**, **inv. 3920**, scan **0339** (left and right).

Two numbers that are less clear in Witness A (`83` in *trecken*, written over another figure, and `27` in *regimenten*) are plain in Witness B.

## How the cipher works

The letter's clear preface explains the system directly: the garrison and field deputies used a rotating cipher disk (**"Circul van t' alphabet"**) covering numbers **`25`–`96`** (explicitly citing `25`–`51` as alphabet numbers, alongside a **`626`-entry word nomenclator** where `626` is the highest code). The deputies warn Maastricht against three security errors: (1) signal numbers `25`–`51` collide with the cipher disk unless written in larger figures; (2) words present in the nomenclator were being spelled letter by letter; and (3) enciphering twenty-line paragraphs on a single disk setting makes the text easily breakable by frequency analysis (*"soo dat ick derve ondernemen 'tselve te ontcijfferen, sonder gedient te zijn vanden Circul van het Alphabet, dewijle de vocalen ende sommige andere letters soo dikwils recurreren, dat die licht uijt te vinden zijn"*), so every line should switch to a new setting letter.

The mathematical rule recovered from the 19-line demonstration passage:

- **Alphabet:** 24-letter Dutch/Latin ring `a b c d e f g h i k l m n o p q r s t u w x y z` (`i = j`, `u = v`).
- **Three concentric homophonic rings:** numbers `25`–`48`, `49`–`72`, and `73`–`96` map modulo 24 onto the 24 letters.
- **Autokey-like initial setting letter:** a capital letter `L` followed by a period both **stands for itself as the initial letter of the next word** and rotates the disk so that `L = 25` (and `49`, `73`). Every subsequent number `n` in `25`–`96` decodes to `ALPH[(idx(L) + (n - 25)) % 24]`.
- **Nomenclator:** numbers `100`–`626` represent whole words and phrases (26 codes attested in the passage, e.g. `239` = *den Grave van Montereij*, `272` = *den Coningh van Vrankrijk*, `538` = *sijn/zijn*, `545` = *trachten*, `546` = *tracteren*, `573` = *van*, `611`/`612` = *wij/Wij*).

Concrete example (scan 0628L, lines 12–14, setting **`T`** = index 18):
- `T.` (*t*) `59` (*e*) = **te**; `546` = **tracteren**
- `92, 45` -> `o, p` = **op**; `34, 83` -> `d, e` = **de**
- `48, 59, 33, 26, 47, 39, 49, 35, 53, 73` -> `s, e, c, u, r, i, t, e, y, t` = **securiteyt**
- `573` = **van**; `397` = **haar**; `479` = **passage**

## What was happening

Dated at Zutphen on 9/19 May 1672 — at the outbreak of the *Rampjaar* (Disaster Year) as Louis XIV's army moved toward the Meuse and Rhine — the States General's Deputies in the Field instruct the Deputies inside Maastricht that they have authority to withdraw forty companies of foot (the regiments of Kirkpatrick, Heeswijk, Zuylestein, and Hofwegen, ten companies each) if the French King leads his army past Maastricht toward Holland or Brabant, and will negotiate with the Spanish Netherlands governor, Count Monterey, for their safe passage. All details come directly from scans 0627–0628.

## Correction of 2 January 2027

`reading_nl.md` and `translation_en.md` began with the example in cipher and did not say that the first half of the letter was left out. That half, all in clear, is the criticism described above; it is now given in full, copied from scan 0627 (right) by an AI reader who had not seen our text, and compared with the second copy on scan 0339 (left). The covering letter on scan 0627 (left), Zutphen, 19 May 1672, signed by H. van Gockinga, says that the words were set beside the cipher to spare the reader trouble; it is not given here. No word of the clear text published before was wrong; the cipher numbers and the count are the same. No person has compared the text with the scans.

## Checks and reproduction

- `python3 targets/maastricht1672/derive_key.py` fits the wheel on the final `T`-setting phrase (*op de securiteyt*, 14 letters) and tests zero-parameter generalization across all 15 earlier disk settings: **143 of 145 letters (98.6%)** match the marginal clear text, versus a mean of **9.5%** (maximum **17.2%**) across 500 shuffled wheels.
- `python3 targets/maastricht1672/decode.py --check` decodes `transcription.txt` with `key.tsv` and verifies **59 of 64 cipher words (92.2%)**. The clear text in the margin gives the other five (*veertig*, *off*, *zuylesteyn*, *by*, *wanneer*), so all 64 count as read.
- `python3 docs/_replay.py maastricht1672 --check` confirms mechanical replay with 0.0% unmarked.
- AI agents transcribed both witnesses from Nationaal Archief scans. No person has checked the images.

## Transcription doubts

- `83` in *trecken* (627R.29) and `27` in *regimenten* (627R.33) - read: `83` and `27` from Witness B (`inv. 3920`, scan 0339), where both are clearly written and yield exact letters (`e` and `t`); in Witness A (`inv. 4573`, scan 0627R) the `83` is written over another figure, and the `27` has the same form as the other 27s of the page. Both can be read there too (review of PR #4980).
- Five shared slips present in both witnesses are left as holes in the strict count: `V,34,58,46,48,38` (*ueerti* for *veertig*, final `g` omitted), `61` (*o* for *off*), `41,37,64,28,94,35,36,46,89,30` (*zuylestezn*, `30=z` for `29=y`), `24,71` (`24` outside `25`–`96` for `26=b` in *by*), and `31,83,71,96,39,63,27` (*wanoeer*, `96=o` for `95=n`).

## Remaining gaps

- Five shared encipherer/copyist slips across both register copies (`veertig`, `off`, `zuylesteyn`, `by`, `wanneer`) - blocker: `needs-physical-access`; both copies derive from the same Zutphen enclosure, and only an uncopied original or the surviving 626-entry word book could confirm whether `61` was an abbreviation.
- The 26 nomenclator values rest on the marginal clear text of this single demonstration passage (apart from `538`, `457`, and `573`, each attested 2–3 times) - blocker: `no-key-material`; the 626-entry word list has not been located.

## Escalation

- [x] siblings: compared both contemporary witnesses (`inv. 4573` scans 0627–0628 and `inv. 3920` scan 0339); Witness B makes two numbers plain that are less clear in Witness A.
- [x] clear-pages: contemporary marginal clear text accompanies the cipher on both witnesses.
- [x] known-keys: compared with the later 24-letter 3-ring wheel in `heemskerck1694` (`26`–`97`, shifted +1); this 1672 disk uses `25`–`96` with the setting letter itself as `25` and as the word's initial letter.
- [x] print: checked repository targets and catalogue; no prior publication of this key found.
- [x] key-rebuild: recovered the exact mod-24 three-ring rule and tested on 15 held-out disk settings (`derive_key.py`, 143/145 = 98.6%).
- [x] retry: verified all 16 disk settings and every code number across both manuscript scans.
