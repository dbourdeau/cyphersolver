# medina1915: A. Medina to Carranza, Tetela de Ocampo, 20 April 1915 (catalogue 4203)

Status: read in part. 9 of 12 cipher words read with nothing supplied; 3 more with letters supplied where an
overtyped or smudged group cannot be read. 74 of 80 groups legible; the key gives the reading's letter at all 74.

Class since 1 Jan 2027: **read (at least 75% of the cipher words)**, by the thresholds of README Conventions; the counts are unchanged. Lines that cite the 95% bar are older.

## What it is

A telegram form of the Telégrafos Nacionales, received at the Palacio Nacional, Mexico City: "12 Tetela de Ocampo 20
ABRIL", to the Primer Jefe (Venustiano Carranza). The museum caption names the sender A. Medina and dates it 1915.
Centro de Estudios de Historia de México Carso, Fondo XXI-4. Seen only in the colour reproduction in Museo Soumaya,
Revista mensual, February 2017, p. 69 (624 x 507 px; not committed). The leaf ends mid-sentence.

The sender reports a retreat in cipher and adds a political remark in clear:

> Honrome comunicar a Ud haberse **tenido que replegar a Tez[i]utlan coronel Escalona** por no haberle sido posible
> **sostenerse co[n]t[r][a] mas setecientos rebel[d][e]s** rendiré Ud parte detallado...

Colonel Escalona has fallen back on Teziutlán, the railhead of the Sierra Norte de Puebla, before more than seven
hundred rebels. The clear text then says the rebels will not enter the Sierra de Puebla, are "not enemies of the
Constitutionalist Government", and only defend themselves against the outrages "our forces" commit daily in their
towns, and mentions a protest over the shooting of an Arellano, brother of the rebel leader Carlos. The cipher hides
the military fact (a Constitutionalist colonel beaten back); the criticism of Carranza's own troops is left in clear.

## The system and the key

Monoalphabetic substitution: each letter is one two-digit group, no homophones seen, groups separated by dots and no
word division inside a run. Two runs, 42 and 38 groups, 18 distinct groups (key.tsv). The key was solved from the
telegram itself (no key sheet or decipherment is known): the Gemini agent found it, Claude rechecked every group.
The groups are not alphabetical (a 53, b 22, c 11, d 62, e 79 ...), so the key is a random table.

control.py: with the real key, 85% of the decoded letters fall in Spanish words of three or more letters (repository
lexicon); 2000 random keys giving the same 18 letters to the 18 groups: mean 24%, max 72%, none as high.

## Transcription doubts

Image: the museum reproduction, enlarged 4-5x with contrast stretched; digits 0/6, 3/8 and 3/9 are close in this
typeface at this size, and each was decided by the decode, never by changing a legible group. Run and group numbers
count from 1.

- run1 g22 `??` - read: not read (letter i of Tez[i]utlan supplied and marked); checked: image, decode, transcription; overtyped: the strike-over between 34 and 98 shows 98 or 93 under another impression; the Gemini agent read 93 (i). Left unread.
- run2 g13 `??` - read: not read (n of co[n]tra, marked); checked: image, decode, transcription; ink blot over the group; the Gemini agent read 88.
- run2 g15 `??` and g16 `??` - read: not read (r, a of cont[r][a], marked); checked: image, decode, transcription; the two groups are overtyped; the first shows a 3, the second a final 3; the Gemini agent read 39, 53.
- run2 g36 `??` and g37 `??` - read: not read (d, e of rebel[d][e]s, marked); checked: image, decode, transcription; covered by an overtyped word; the Gemini agent read 62, 79.
- run1 g1 `01` - read: t; checked: image, decode, transcription; a dot is printed into the 0; the group repeats as t in run1 g19 and g24 and run2 g4, g14, g22 and g28.
- run1 g15 and g16 `61` (g) and `53` (a) - read: g, a; checked: image, decode, transcription; 61 could be taken for 01 at this size; it occurs once, in replegar.
- run2 g17 `95` - read: m; checked: image, decode, transcription; the second digit is faint; 95 occurs only here (mas).

Faint marks between the typed lines (bleed-through or pencil) are not legible in this reproduction; none is used.

reading.md gives the clear text and the cipher words; a letter in [ ] there stands where a group cannot be read and is
supplied from the legible letters of the same word, not from the key.

## Remaining gaps

- The six unreadable groups above - blocker: needs-physical-access (a scan of the original in CEHM Carso, Fondo XXI-4).
- The continuation of the telegram and the sender's identity (only "A. Medina" from the museum caption) - blocker: needs-physical-access.

## Escalation

- [x] siblings: no other April 1915 Fondo XXI-4 telegram is online to test the key on.
- [x] clear-pages: the clear text (rebels in the Sierra de Puebla, a report to follow) fits the decoded retreat.
- [x] print: no publication of a decipherment found (PRIOR_ART.md).
- [x] known-keys: the key is solved from this telegram; the four-band tables of gonzalez1916 and the Carranza keys in the repository are different systems.
- [x] key-rebuild: not needed; every legible group has one value.
- [x] retry: the unreadable groups were not guessed into the transcription; their letters are supplied only in the reading, marked.
- [ ] physical: the original not seen.

## Checks

- `python3 docs/_replay.py medina1915 --check`
- `python3 targets/medina1915/control.py`
- `docs/_check_profile.py`, `docs/_check_terms.py`, `docs/_check_reading.py`: results in the PR.

## Who

William L. L. Williams V (williamsv) directed the work. The Gemini agent (Google) solved the substitution and made the
first transcription. Anthropic Claude Opus 5.5 checked every group on the image, decided each reading and wrote this
folder.
