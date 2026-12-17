# Two family cipher postcards, 1900 and probably 1902

Status: read in part. The two picture sides share the same 18 core values. The collated edition has **80 of 106 exact cipher words** (75.5%). The rose card has 38 of 52 and the Alzey card 42 of 54. Each bracketed word counts as a hole. Johannes signs the rose card. Whether the Alzey card is by the same person remains open. [Source and attribution](SOURCES.tsv) · [Short English write-up](WRITEUP.md)

## Method and replay

The two project readings each inferred the core from the rose card's cipher alone. The arrival phrase `18y2 k47728 f329 042b28` gave *angekommen hier soeben*. The repeated `7238` and `3:` give *mein* and *ich*. The two stacked points are one cipher sign, transcribed `:`. The digits 1–5 stand for *a, e, i, o, u* and 6–0 for *l, m, n, r, s*. On the cold pass the 18 core values agree one for one with the first pass. The cold key records six further candidate initial forms. It uses the common value for sign classes whose contexts sometimes call for *s/z*, *o/u* or *h/f/j*. The collation leaves the alternative forms open rather than imposing polyphony on the key. [Key](key.tsv) · [Original variants](frozen/)

Each exact transcript omits the clear dating and display text. The separator-like commas are represented by spaces, and the one obvious gap within *angekommen* by `+`. The sideways lines follow the body and closing on the rose card. `?` or a bracketed sign in the transcription represents one uncertain cipher sign. Enciphered length counts those positions, while distinct counts exclude unknown signs. The reading files mark emendations and doubtful words with square brackets. English translations carry those uncertainties where they affect the meaning.

The first frozen key on Alzey gives **44 lexicon hits in 46 eligible words**, against a best of **15** from 4,999 seeded maps. This denominator takes only groups fully mapped by the 18 signs with at least three plaintext letters. The independent cold pass used a character-weighted lexicon score. Alzey scores **194 against 28** and the rose card **212 against 41**, each against the best of 199 shuffles. The rose card is the key's construction material. The cross-card freeze was local and the shared opening was already visible. These are cross-card controls with fixed maps, with no repository holdout result.

The cold direct word counts were 44/54 for Alzey and 38/52 for the rose card. Its tentative contextual readings covered 54/54 and 52/52, with conjectures marked. In the staged Alzey edition both faint *Liebchen* groups and *habe* are counted as holes, while the collation supports *doch*. That gives 42/54. The first pass divides the disputed span after *Bahn* into three groups and the cold pass into two. The staged count follows the latter. The repository's letter-folded replay counts 86/106 exact and 20 marked differences. It ignores accents, case and i/j distinctions and therefore has a different numerator. [First test](frozen/first/TEST.txt) · [Cold results](frozen/cold/RESULTS.json) · [Stage test](tests.json) · [Marked differences](replay.tsv)

From the repository root, run `python -I targets/alzey1900/verify.py` and `python docs/_replay.py alzey1900 --check`. The first script reproduces both sets of shuffle scores with the repository's German lexicon and checks the bracket accounting. The second checks that the key reproduces the editorial reading wherever it is unmarked.

The write-up added a letter-model test (`python docs/_validate.py alzey1900`, 15 December 2026): `mk_validation.py` pairs each sign of both cards with its `key.tsv` value in `validation.tsv`. On 472 valued signs, model de-modern, the key output scores -1.985 per letter, random keys -6.914 (z 6.0, n=200) and the best of six refits on shuffled ciphertext -4.103; verdict pass.

## Transcription doubts

- A opening and line 2 - read: `K3d:28` with *Kindchen* supplied, `d?9` for *dir*; checked: image, decode, two transcriptions. The inner sign of the endearment and the middle pronoun figure remain faint.
- A pain and return - read: *Schmerzen* and `f1?2` as *habe* or *hätte*; checked: image, decode, two transcriptions. The latter has competing b-like and t-like calls.
- A two late endearments and the station clause - read: probable *Liebchen* twice and *musste aber*; checked: image, decode, two transcriptions. The first copy of *Liebchen* is fainter, and the earlier pass read *Mutter bei der* after *Bahn*.
- A last line - read: *Schreibe mir doch bitte wie es dir geht*; checked: image, decode, two transcriptions. The figure before b in *Schreibe* is uncertain. Two strokes after `d4` favor *doch*. The final t in *geht* is faint.
- B opening and arrival - read: `632:28`, contextual *Liebchen*, and `w?66`, *will*; checked: image, decode, two transcriptions. The opening lacks b, and the second sign in *will* is overwritten.
- B middle - read: `f2t0t` as probable *jetzt* and `Z4y28` as probable *Tagen*; checked: image, decode, two transcriptions. The matching cross-strokes in *jetzt* support the cold transcription. The initial and vowel of the other word stay uncertain. The raw output is *Aogen* under the cold map.
- B closing - read: uncertain capital at the start of *Sendet* and `iohannes`; checked: image, decode, two transcriptions. *Johannes* is the name in the editorial reading.

[Detailed collation](collation.tsv) · [Initial readings](frozen/first/READINGS.md) · [Cold readings](frozen/cold/COLD_READING.md)

## Remaining gaps

- A, opening and faded words at the lower right - blocker: illegible. The opening, both late *Liebchen* groups, clause after *Bahn* and several worn signs stay qualified.
- B, overwritten vowel and wording after nächsten - blocker: illegible. The thickened writing and similar sign shapes support contextual proposals.
- Place, year digit, authorship and addressees - blocker: needs-physical-access. The exact B place heading and A year remain unresolved. The visible picture sides do not carry addresses. A has no legible signature in its message. The forum title and the shape of the last year digit support probable 1902.

## Escalation

- [x] siblings. Both posted family witnesses were used. The source post describes more cards from the collection.
- [x] clear-pages. The two posted picture sides were checked. The visible clear writing gives headings and dates, and the source discussion supplies neither address face.
- [n/a] known-keys. The earlier search located no key for this correspondence. The parallels in the prior-art note supply only individual conventions or different assignments.
- [x] print. The earlier review checked the German postcard literature and the forum's related cases without locating an earlier reading of these two cards.
- [x] key-rebuild. Independently inferred and compared the shared core and recorded tentative forms outside the core.
- [x] retry. The earlier image collation compared both passes on the doubtful spans and kept its proposed corrections separate from the original files.

## Sources and credit

Jens (Sellighsphire) posted the scans in January 2025 from his family's collection. Andrew Beling (ajbeling) directed the research and contributes the cipher, solution and transcriptions with AI agents. The independent cold image pass and collation used OpenAI Sol (high) on 12 December 2026. The package preserves both original transcriptions, their local test records and the collation. It links the hosted images. [Original post](https://philaforum.com/forum/thread/42579-verschluesselte-postkarten-1900-1902/?postID=552995#post552995) · [Source list](SOURCES.tsv) · [Prior art](PRIOR_ART.md)
