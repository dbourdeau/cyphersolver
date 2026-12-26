# grec2228: BnF Grec 2228, ff. 12v-13v, remedies and love charms in cipher

Status: finished (read with the period key on the same leaf; write-up `docs/grec2228.html`)

Paris, BnF, Grec 2228 (Gallica `btv1b107221527`, views 17-18). A medical miscellany bound from three parts. **Date of the cipher leaves: second half of the 15th century**, per
Pinakes (diktyon 51857): ff. 1-31 and 243-248, paper, s. 15 (2/2), which holds ff. 9-14 with the cipher; ff. 32-119, paper, mid 14th c. (the notes of 1402-1403 on f. 91v are here); ff. 120-242,
parchment, late 11th-12th c. The BnF catalogue gives the 14th century for the whole (with 11th-century parchment); the first version of this record followed it (corrected 25 Dec 2026, pointed out by a parallel session).
Miguet 2023 (*Galenos* 17, 37-52), not opened, proposes a new dating of the volume or a part of it. Omont: "(9) Anonymi collectio remediorum, fine cryptogr., initio mutila".
The remedies on ff. 9-12v are numbered. Items 64-68 on f. 12v are five secret alphabets; from item 69 to the end of f. 13v the remedies
themselves are in cipher: 176 lines in five columns. Found in the sweep `research/sweep_2026-12-25_bnf_greek/`.

## Result

Homophonic substitution. The signs come from the five alphabets listed just above the text, mixed freely, but mostly from the first
(2,992 of 3,493 live signs, about 86%). 53 signs are used for 24 letters. Some words and a few single letters are in ordinary Greek writing (461 letters).
The plaintext is vernacular Greek spelled by sound (κε = και, εμα = αίμα). All 176 lines read: 23 recipes. Text: `reading.txt`; English: `translation.txt`;
raw decode: `decrypt.txt`; signs: `transcription.tsv`; key: `key.tsv`.

Conceiving (R02, R04, R06, R07, R09, R17), begetting boys (R03, R20), not conceiving (R05, R11), love (R12-R15, R19, R21-R23), a man's arousal (R08), a child's vomiting
(R01), winning a case before an emperor or governor (R10), making spells lose their force (R16), binding a tongue (R18). R numbers are ours;
the manuscript numbers only 69-75 and 85-87. Eleven recipes stand between 75 and 85, where only nine numbers are free.

κεφαλή (R10) beside βασιλεύς, as the person before whom one has a case, is the late Byzantine title of a provincial governor, so the
recipe may be older than the leaves. Nothing in the text names a place.

## Key

`key.tsv` has the 120 signs of the list and the two extra signs used in the text. Differences between list and text:

- **π1**, the pi of the first alphabet, is always **ν** in the text (53 times; its light form N another 29). π is written π4, two strokes above a bar.
- **ψ5?**, a waved cross with a curled foot, stands for ψ seven times; it looks as much like φ5.
- **The sign like 6** is β (β1); in items 69 and 70 it also stands four times for ρ (ρ4 of the list has this shape).
- **N** and the plain ring **o** (ο) are not drawn in the list.

## How it was read

The key is on the page. One AI agent transcribed the signs by shape, line by line (`transcription.tsv`). A second agent, working separately
from the same images and list, read the text letter by letter (`second_transcription.txt`). Line by line the two agree on 97.3% of 3,928 letters, and on 98.0% when
η, ι, υ and ο, ω count as one sound (measured before the corrections). The differences were settled on the image and are noted in `transcription.tsv` (CHECKED).
Both agents and the editor are the same model family, so this is not an outside check.

The reading was then set against the key output (`docs/_replay.py`): 3,481 of 3,493 signs have the value the key gives, compared by sound, 11 differ with a mark
in `reading.txt`, one is left unread.

Passages improved after the two transcriptions: ἀπὲ τὰ νε[φ]ρά "from the kidneys" (R06; the scribe drew ε, or a careless φ, before ρα), ὅταν ἔνι
εἰς τὰ συνήθιά της "when she is in her monthly courses" (R07), ὡσ[ὰ]ν χοῦς "like dust" (R12), Διὰ [ν]᾽ ἀργήσουν μάγια "so that spells
lose their force" (R16; the sign is μ, one stroke more than ν), μετ᾽ ἀπὸ τρεῖς ἡμέρας (R04).

## Earlier work

Ruelle (1913, no. 5) calls this the longest Greek cryptographic text and matches signs with the alphabets, but prints no reading. Omont only lists it.
Zellmann-Rohrer (2016) prints a plain charm from f. 28r, not these leaves. The studies in the Pinakes entry concern other texts of the volume (not opened).
Pinakes cites for ff. 9-14 only Omont. Sonderkamp 1987 and Miguet 2023 (not opened) are the likeliest to discuss these leaves. Berlin, Phillipps 1532, copied from this manuscript according to Sonderkamp, has no recipe
collection in its catalogue records (Studemund-Cohn 1890, no. 128; Pinakes 9433; checked by a parallel session). A magical manuscript in St Petersburg (RNB gr. 646) is said to be largely in a cryptographic alphabet (Zellmann-Rohrer, DOP 72, n. 15; reported by a parallel session, not opened here); not compared.
The project's harvest of DECODE has no record with this shelfmark. Web searches for the shelfmark and for the ingredients found nothing. This is not a full literature search.

## Remaining gaps

- R01, το μαβισκανας (line 12v.03) - blocker: too-short; every sign has a value, the ν doubtful; the word, which should name an animal or plant with a "tail", is not identified.
- R01, small sign after ουραν (line 12v.04) - blocker: too-short; may be a stroke that closes the item.
- R10, καθρεπτιι ατι προσοπιδι (line 13rb.32) - blocker: too-short; signs clear; ἀ[ν]τιπρόσωπος "deputy" is a guess, καθρεπτι unexplained.

## Transcription doubts

- ν3 (12v.03, μαβισκανας) - read: ν; checked: image, decode, transcription; the second transcription left it open.
- last sign (12v.04) - read: τ; checked: image, decode, transcription; tiny, below the line; not in the second transcription.
- α (12v.25, μητρα) - read: α; checked: image, decode, transcription; first taken as a letter and a ring, it is one lying ∞ with a break.
- α (12v.26, τα πω) - read: α; checked: image, decode, transcription; two joined rings.
- ω1 (12v.27, ευγωλι) - read: ω; checked: image, decode, transcription; α is meant (εὐγάλῃ); perhaps a broken ∞.
- φ1 (13va.09, μφ γινεκα) - read: φ; checked: image, decode, transcription; ε is meant (μὲ); the two shapes differ by one bar.
- π4 (13va.36, με πον) - read: π; checked: image, decode, transcription; τ is meant; two strokes for one.
- συ (13rb.09, συνιθια) - read: συ; checked: image, decode, transcription; ordinary letters run together; the second transcription left the sign open.
- ρ1 (13va.18, κρατις) - read: ρ; checked: image, decode, transcription; first taken as ε; no bar.
- λ1 (13ra.31, μολοχι) - read: λ; checked: image, decode, transcription; drawn like χ1 without its foot.

## Escalation

- [x] siblings: ff. 9-14 opened: the rest is in ordinary writing; no other cipher found in the volume's catalogue entry.
- [x] clear-pages: none; the small note above 12v.05 only repeats the title of item 70.
- [x] known-keys: the five alphabets of f. 12v are the key.
- [x] print: Omont, Ruelle, Zellmann-Rohrer, web searches: no reading.
- [x] key-rebuild: values corrected from the text (π1, ψ5, ρ4; N and o added).
- [x] retry: the doubtful passages read again on the image; five improved, two words left.
