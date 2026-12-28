# Independent check of the A1 decode (19 Oct 1755), 25 Dec 2026

Done by the independent checking agent (Opus 5.5), which transcribed the A2 clear copy. I changed no key, decode, rule or script and did not open `A1_inferred.tsv`. The hashes of K_A1, A2_words_from_clear, a1_check.py, the A1 decode, PROTOCOL_A1_test.md and A1_settled all match `HASHES_A1.txt`.

## Result
- **None of the 96 A2 word values is wrong.** I checked each one against the group at its index in `A2_settled.txt` and against the clear copy I read from the image. Every value stands at the right place in the copy.
- **The count of 162 of 409 is confirmed.**
- **The A1 decode reads as Dutch in many short stretches, but it is far from read.** 247 groups have no value, and most of what reads is common function words.
- **The neighbour-pair check numbers are confirmed** (48 of 63 pairs = 76.2%; highest control 73.0%). By the protocol's own rule this is **undecided**, because there are fewer than about 100 pairs. It is not a pass.

## 1. The rows of `keys/A2_words_from_clear.tsv`
- **The rows themselves.** All 96 index-to-group pairs agree with `A2_settled.txt`. K_A1 is exactly K_B2B3 plus these 96 groups, and no K_B2B3 value was changed.
- **Right, and confirmed elsewhere in A2.**
  - c186 `tot`: the row's own place reads "te" in the copy ("Sluys te Duynkerken"). The value is confirmed at three other places: "fonds tot dit Werk", "tot Versailles", "tot Minister".
  - b116 `naar`: stands for "na" twice: "bij-na drie duizend", where the copy has "by de", and "na Corsica".
- **Right as parts of words.** These are used as the code uses them: 1275 bouwen (op-bouwen), 3529 komen (inge-komen), t492 regel (maat-regulen), 3620 land (Ey-land), 2237 effens (t-effens), 3635 last (ge-last), t101 part (de-part-ement), 3963 met (met'er).
- **Groups with s or d marks.** s278, s182, s287, d487, d383, d917, d544 and d915 are all names or titles. The copy gives each exact group, so the protocol allows them.
- **Out of alphabetical order, but at the exact place in the copy.** I mark these right. The code is not strictly alphabetical: B2 and B3 also show zullen before zulk.
  - v322 werk
  - t696 schepen (perhaps filed under *schip*)
  - 3734 linie
  - c990 vrezen
  - n511 aldaar
  - 3470 konnen (perhaps filed under *kan*)
  - c861 volgens
  - b186 naam
  - 1957 deswegens: fits if spelled *dieswegens*, between die 1949 and dienstig 1960.
- **The order agrees with the alphabet elsewhere.** t807 sluis sits between schrijven and smakelijk. c625 verschijnen sits after verscheide. The number words run in numeric order: v674 drie, v677 zes, v683 twaalf, v690 negentien, v692 dertig, v700 duizend.
- **Wrong: none. Doubtful: none beyond the order notes.**
- **Rows that occur in A1** (group, value, times in A1):
  - c186 tot 2, v298 wel 1, 1746 daar 1, 1901 deze 1, 228 doen 1, 1349 bij 1, n511 aldaar 3, t492 regel 1, 3470 konnen 2, b116 naar 2
  - v330 werden 2, 2237 effens 1, 1516 commissie 2, c861 volgens 1, 3856 marquis 1, n545 ambassadeur 1, t897 staat 2, 1813 declareren 1, 3963 met 1, v469 zenden 2
  - In all: 29 valued A1 groups rest on A2 values, and 133 on K_B2B3.

## 2. Recount of A1 (my own script, from `transcripts/A1_settled.txt` and `keys/K_A1.tsv`)

| Kind | With a value | Without |
|---|---|---|
| Word groups (all marks except the letter section) | 157 | 137 |
| s-groups | 5 | 11 |
| d-groups | 0 | 5 |
| Letter section (unmarked 1-240) | 0 | 94 |
| **All** | **162** | **247** |

**162 of 409 = 39.6% confirmed** (word groups: 157 of 294).

Some of the valued groups are affixes, not words:
- The 5 s-groups are s304 `ge` three times, s322 `zig` and s324 `lijk`.
- b430 `on`, a word-section affix, is also counted as a value.
- That leaves **156 groups with a value that is a whole word or phrase**.

## 3. Reading the A1 decode
`_` marks a group with no value; `·` marks a letter-section group.

    0   in antwoord op _ _ · · _ _ de _ te _ dat (de) _ _ · _ van _
    20  aan _ _ _ _ _ heer · · · · · · · · naar _ zoude vertrekken als
    40  _ of het _ waar _ dat _ _ _ plaats van den marquis de · on · · ·
    60  aldaar zoude _ _ minister _ daar op hebbende _ dat (de) _ van heer · · · · · ·
    80  · · misschien in _ _ zoude _ en dat _ tot _ had niet _ tegenwoordig · _ ·
    100 ambassadeur _ staat te _ _ wel _ _ _ commissie aldaar _ te _ _ ik _ _ _
    120 nemen om _ te _ _ die/dien _ commissie zoude _ aan _ minister heeft _ tot antwoord _ dat
    140 bij tegenwoordig · _ men _ voor _ _ _ _ _ naar _ te zenden _ _ te vernemen
    160 · _ van _ bij al _ de _ · zake · · · · _ _ _ _ ·
    180 · · · _ · _ met _ _ _ ge · _ · · · van een _ _
    200 ge volstrekt · · · · _ werden zoeken · men van deze _ · _ alle · · · ·
    220 regel te nemen om te weten _ · zig te konnen _ als _ _ staat van wegens de koning op
    240 nieuws te _ _ waar · _ en _ van (zijne) majesteit voor _ ik ben informeren dat _ aan _ _
    260 zoude _ hebben om _ _ en een _ _ man · · · · · · _ deze _
    280 · · · · _ werden en _ · · · verzoek _ hand · · · _ _ de
    300 · · · · · · _ _ · · · · · _ · goede _ _ _ _
    320 _ lijk zoude te _ _ dog _ · effens · declareren hebben dat (de) _ van _ _ _ zoude
    340 _ zenden _ _ · _ te _ _ _ _ te doen _ of _ zo · · zal
    360 _ _ aldaar volgens apparentie konnen _ de _ _ · · · · _ _ werden _ _ _
    380 _ en _ der · alle _ _ nemen al _ het zeker · · _ nog · koning _
    400 een ge _ te van het _ _ niet _

**Stretches that read as Dutch in context:**
- "In antwoord op" (the opening, 0-2)
- "naar _ zoude vertrekken" (35-38)
- "plaats van den marquis de" (50-54)
- "aldaar zoude" (60-61)
- "daar op hebbende" (66-68)
- "had niet" (93-94)
- "commissie zoude" (128-129)
- "tot antwoord _ dat" (136-139)
- "naar _ te zenden" (152-155)
- "te vernemen" (158-159)
- "alle · · · · regel te nemen om te weten" (215-225). The four letter groups before *regel* match A2's "alle maat-regulen", where the same t492 *regel* follows four letter groups.
- "zig te konnen" (227-229)
- "van wegens de koning op nieuws te" (234-241). "op nieuws" also occurs in B2.
- "van (zijne) majesteit" (249-251)
- "ik ben [ge]informeert dat" (254-256)
- "zoude _ hebben om" (260-263)
- "· effens · declareren hebben dat de" (329-334): *t-effens*, as in A2, and *[ge]declareert hebben*
- "te doen" (351-352)
- "aldaar volgens apparentie konnen" (362-365)
- "het zeker" (392-393)

**Stretches that do not read as Dutch, or read badly:**
- "ge volstrekt" (200-201): *ge* before *volstrekt* is not Dutch, unless *ge* closes a spelled word that ended in the letters before it.
- "_ werden zoeken · men van deze" (206-212): "werden zoeken" is odd. B3's v545- was "gezogt", so this may be "werd gezocht", but that is not what the values say.
- "dat (de) _ van heer" (70-73): no article before *heer*; a gap may hold it.
- "dat bij tegenwoordig" (139-141), and "staat te" after *ambassadeur _* (100-103): these do not join up.
- "bij al _ de _ zake" (164-170): fragmentary, with no clear sense.
- "lijk zoude te" (321-323): an affix, then words.
- "nemen al _ het zeker" (388-393): weak.
- The rest is gaps or single words with no context. Long runs at 270-320 are mostly letter groups and unknown groups.

**What the letter seems to be about.** These are inferences from the counted values only.
- It answers something ("In antwoord op") and later mentions an answer ("tot antwoord").
- A gentleman whose name is spelled out (heer + 8 letter groups, 26-34) "zoude vertrekken" (was to leave).
- There is talk of the "plaats" (post) of a "marquis de …on…" (not L'Hôpital: A2 spells that name differently), of a "minister" (twice), an "ambassadeur", a "commissie" (twice), sending ("te zenden"), learning ("te vernemen"), and measures to be taken ("maatregel te nemen").
- It refers to the King ("van wegens de koning", "(zijne) majesteit", "koning" near the end), and something is "gedeclareert".
- My guess, an inference only: diplomatic appointments, and a commission dealt with by the French ministers, in Oct 1755. Nothing in the counted values names the subject (for example the herring and salt-fish matter of B2), and I do not claim it.

## 4. Neighbour-pair check
- I reran `python3 code/a1_check.py keys/K_A1.tsv transcripts/A1_settled.txt transcripts/A2_clear_11787.txt`.
- Output: reference pairs 271,167; **63 pairs, 48 found = 76.2%; controls mean 52.7%, max 73.0%; above every control**. This is identical to `check/A1check_result.txt`.
- Under the protocol this is **undecided**, because there are fewer than about 100 pairs. The A2 plant (41 pairs, 78.0% against a control max of 82.9%) shows how little power the check has at this size.
- One more caution: the reference includes the A2 clear copy, from which 29 of A1's valued groups take their values. A phrase that repeats from A2 ("volgens apparentie") is found by the real key, and the shuffled controls cannot reproduce it. That is real evidence of a shared phrase, but it raises the real score a little against the controls.

OPEN:
- A1 needs a clear copy (see PRIOR_ART_A1.md), or a reading of the letter section, before it can be called read. At present 39.6% of groups have a value, and much of that is function words.
