# Malisudan to Ferasudan, Khartoum, 26 February 1914

**Key recovered; text decoded, not read.** WINDSOR with I and J sharing one position gives
`ZHOWELLSREEXAMINATIONSTOP` on the preferred five groups, 25/25 letters.
The likely reading is “Howell’s re-examination. Stop.” The two dictionary
code words and the uncertain name count as three holes, leaving **2/5
cipher words certain** over the whole telegram. The estimate treats each
code word as one plaintext word, since its extent is unknown. The opening
Z is a probable framing sign, retained in the literal decryption.

Durham University Library, Abbas Hilmi II papers, HIL/65/1122, unit
HIL/65/1–1127, frame 310 of 312, left form, G 13 no. 1796. The date, station
call signs and number are on the contemporary clerk’s copy. The two
dictionary words occur in the clear wrapper immediately before the cipher.
The sender says referral to Dawa may be unnecessary because the examination
is already under way and leaves Kabbud Cairo to seek authority directly if
needed. The reading supplies the probable subject of that examination.

[Durham viewer](https://n2t.durham.ac.uk/ark:/32150/t1mh128nf091.html) ·
[IIIF canvas](https://iiif.durham.ac.uk/manifests/trifle/32150/t1/mh/12/t1mh128nf091/canvas/t2tbc386v67d) ·
[Native-scale region, five groups](https://iiif.durham.ac.uk/iiif/trifle/32150/t1/mh/12/t1mh128nf091/b6122f3e19f0e87a4f26e79826dc3951.jp2/750,2510,2920,770/full/0/default.jpg)

## Prior work and reading

Daniel Bourdeau’s Durham survey identified and first transcribed the
five groups and recorded the clear continuation and both ink alternates.
The survey found no corresponding clear copy in the checked runs. Brice
Dudout’s independently reconstructed 1908–09 alphabet and prior reading of
HIL/64/400 supply a historical comparison, including the contextual V in
HAVE and the use of framing signs. The Sudan clerks made the surviving
copies. No period decipherment of 672 has been identified. Andrew Beling,
with AI agents, recovered the WINDSOR alphabet and the reading proposed here.
[Durham survey](../../research/sweep_2026-11-15_wave16_durham/notes_hil65_b.md) ·
[Sirdar 1909](../sirdar1909/NOTES.md) ·
[Catalogue 2909](https://cyphersolver.com/solve/2909.html)

The December 6 attempt applied both reconstructed May 1913 keys and failed
on all four tapes. It also tried an English word segmentation search over
partial reciprocal tables, including padding variants. That failed on the
target and on a known control containing proper names. The earlier Sirdar
key likewise gives no convincing five-group reading. Using the construction
independently observed in related tables, the December 13 search enumerated
keyword alphabets. Candidates were scored from the cipher letters. The
visible word “examination” informed the judgement of the resulting English
and was known before the search.

A. B. B. Howell was appointed a second inspector in the Sudan Finance
Department effective 1 January 1913. This is one possible identification,
found after the reading. The initials and subject of the examination are
absent from the groups. HOWELLS could also be a surname. “Dawa,” “fss” and
“Kabbud” follow the survey’s readings of the clear wrapper. No names or
abbreviations are silently expanded. [Sudan Government appointments, p. 36](https://www.durhampriory.org.uk/slp/SGAppointments_v3.pdf#page=36)

## Transcription doubts

- Group 2, fourth sign (position 9, Q/G) - read: Q; checked: image, decode, independent transcription; a blind GPT‑6.2 Sol reading on 13 December chose G. Comparison with the G of Aglossa on the same image favors Q because the descender of the cipher sign is unlooped. G is retained and gives GEEXAMINATION under the merged alphabet.
- Group 3, second sign (position 12, N/U) - read: N; checked: image, decode, independent transcription; both first readings favor N; the survey read N and also recorded U as an alternative. U yields REESAMINATION and scored slightly higher statistically. The recorded choice follows the ink.
- fss (first line of the wrapper) - read: fss; checked: image, decode (clear text), independent transcription; both the survey and the cropped blind pass give fss, with lower confidence on the abbreviation in the latter. No expansion offered.
- Dawa (fourth line of the wrapper) - read: Dawa; checked: image, decode (clear text), independent transcription; the survey and blind pass agree, with lower confidence on the name in the cropped pass.

## Remaining gaps

- Aglossa and fistularia - blocker: open-codes; dictionary entries of unknown extent remain unresolved, independent of the letter substitution.
- HOWELLS and opening Z - blocker: too-short; the literal output supports a name and possible framing letter. The person, possessive and significance of Z remain uncertain.
- Independent key check on another 1914 message - blocker: too-short; these 25 letters all took part in the search and no duplicate or same-key passage has been identified.

## Escalation

- [x] siblings. The Durham survey checked the neighboring HIL/65 forms; frame 310 right is a separate telegram.
- [x] clear-pages. The survey checked for duplicate clear copies in the neighboring February run and identified the two May clear-copy pairs.
- [x] known-keys. Both May keys and the earlier Sirdar transfer fail. HONESTY and MAJESTY also fail as direct keys on the four variants.
- [x] print. The survey and subsequent catalogue checks found no prior plaintext. The published appointments list offers a possible identity only.
- [x] key-rebuild. The full set of five-letter groups was searched under keyword-derived reciprocal alphabets. The separate dictionary words need a different source.
- [x] retry. Both sign alternatives were replayed under both I/J conventions, and the unclear dictionary words are retained.

## Reproduction

Run `python3 -IB replay.py` from this directory. It rebuilds `key.tsv`
from WINDSOR, checks the letter ledger and full literal output and prints
all four variant tapes under two alphabet conventions and both failed May
keys. The preference for the merged alphabet gives H at position 2 where
the 26-letter fold gives J. The leading Z stays in `decryption.txt`.

[Search plan and result tables](source/README.md) preserve the scoring
diagnostic, including the historical control that ranked third and all 199
shuffled maxima. This is an in-sample fit. The search and shuffled
comparisons never use a held-out portion of telegram 672.

The repository’s standard statistical validator requires at least 40 read
tokens and 80 letters. The 25-letter stream is too short under that rule.
The aligned input is in `validation.tsv`.

The word replay matches three normalized strings, including HOWELLS. The
reading counts only two as certain because the division and interpretation
of HOWELLS are open. The two dictionary words remain holes in both counts.
The [optional search](source/README.md) reproduces the ranking and shuffle
tables when supplied with the three original external inputs.

## Readings on ww1ciphers.com, from George Lasry's requests of 2 January 2027

His records are copied into [ww1ciphers_lasry.md](ww1ciphers_lasry.md) with their credit lines. Measure: `research/ww1ciphers_lasry_2027-01-02/measure27.py`.

- [Malisudan, Khartoum, to Ferasudan, Cairo, 26 February 1914](https://www.ww1ciphers.com/m/4404). 100% of the words of his text stand without brackets. Our own key on our own transcription gives 100% letter for letter. State kept: his record covers another part of the document, or cuts it differently.
