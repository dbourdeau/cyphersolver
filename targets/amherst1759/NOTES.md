# amherst1759: Amherst and Prideaux's letter cipher, June 1759 (Niagara campaign, on the eve of the siege of Quebec)

Status: read in part. Amherst to Prideaux, Camp at Lake George, 29 June 1759, 879 signs in cipher with no
decipherment on the copy: 180 of 203 cipher words read (0.887), 23 holes. The cipher's rule was rebuilt from
Prideaux to Amherst, 8 June 1759, whose two cipher passages carry a decipherment of the time in the margin. Two frozen
tests, stamped by FreeTSA before they were run, passed (below). Amherst's own journal gives the same news in clear; it fits the reading.

Class since 1 Jan 2027: **read (at least 75% of the cipher words)**, by the thresholds of README Conventions; the counts are unchanged. Lines that cite the 95% bar are older.

**Not claimed as a first reading.** Amherst's outgoing letters of June-August 1759 are in TNA WO 34/80, which is not
online and was not checked. A clear copy of the 29 June letter may be there. Until it is seen, this reading is ours
but may not be the first.

Contributed by Andrew Beling, with AI agents. AI agents did all of this work on Thursday 3 Dec 2026. No person has
checked any of it: not the transcription, the rule, the reading or the counts.
- An orchestrating agent (Claude Opus 5.5) found the letters' place on the film through a helper, read the margin
  decipherment, rebuilt the rule from passage 1 and its decipherment, froze and ran the tests, and wrote the reading.
- Two helper agents (Claude Opus 5.5) transcribed all four pages blind: without the key and without each other's files.
- Two further helpers (Claude Opus 5.5), which had seen neither the key nor any decode, settled on the image the 18
  places where the readers differ and the 29 signs a reader had marked doubtful or with a second choice.
- A cold-checking agent (Claude Opus 5.5), which did not build the folder, reran the scripts, decoded the settled text
  with its own implementation of the rule, and checked the counts and claims; its corrections are made.
- Two search helpers (Claude Opus 5.5) located the letters in WO 34/46B and paged the rest of that volume and its
  neighbours.

## The documents

Both are in **The National Archives (UK), WO 34/46B**, Amherst Papers, "Correspondence between Commander-in-Chief and
various senior officers (including Major-General James Wolfe), 1756-1761" (Discovery C2718265). They are read here from
**Library and Archives Canada, MG 13, WO 34, microfilm reel C-12845** ("Roll 9": vols 46A, 46B, 47-49), digitised on
Canadiana Heritage: https://heritage.canadiana.ca/view/oocihm.lac_reel_c12845 (one image: add /<number>, e.g.
https://heritage.canadiana.ca/view/oocihm.lac_reel_c12845/409). The reel does not show the
eighteenth-century manuscripts. It shows a neat later transcript made for the Public Archives of Canada, with the
original page numbers in the margin and the copyist's notes ("A.L.S.", "Copy", "sic", "in another hand"). Every sign
read here is the copyist's sign. No image is in this folder; image numbers below are those of the Canadiana viewer.

| document | original pages | reel C-12845 images | what is on the copy |
|---|---|---|---|
| Brigadier General John Prideaux to Amherst, Little Falls, 8 June 1759 (A.L.S.; endorsed received 11th, answered same day) | 253-254 (255 blank, 256 endorsement) | 409-410 | two passages in cipher, 260 and 185 signs, each with a decipherment in the margin "in another hand" |
| Amherst to [Prideaux], Camp at Lake George, 29 June 1759 (signed "Jeff Amherst") | 309-310 | 457-458 | two passages in cipher in word groups, 879 signs over the two pages (535 and 344), no decipherment |

The addressee of 29 June is not on these pages. It answers a letter "of the 21st Instant" from a commander with
Indians and prisoners, and the copy before it (image 456, ending p. 308) is addressed to Brigadier General Prideaux.
The letter's own text ends: "this will stop them from sending a man your way". Prideaux commanded the expedition
against Niagara; he was killed there on 19 July 1759 (Amherst's Journal; a note in the Johnson Papers gives 20 July). That it is to Prideaux is our inference.

## The system and the key

A periodic letter cipher with five alphabets. The alphabet has 25 signs: a to z without j and v, and the sign &
(plaintext j is written i, and v is u). Number the signs 0-24 in that order (a b c d e f g h i k l m n o p q r s t u w
x y z &). A plaintext letter at number 5g + c (g = 0-4, c = 0-4) is written with the sign at number
5c + g + 1 + (i mod 5), counted modulo 25, where i is the letter's position counted from the first letter of the
passage. In other words, the alphabet written in five rows of five is read off by columns, and that mixed alphabet is
slid by 1, 2, 3, 4, 5 in turn. `key.tsv` gives the five alphabets; `scripts/decode.py` is the rule.

**How it was found** (key recovered from adjacent plaintext: the decipherment of the time on the same letter).
Aligned against its margin decipherment, passage 1 of Prideaux's letter (260 signs) has no conflict over its first 60
letters for a period of 5 and its multiples, and from 1 to 28 for every other period from 1 to 29
(`scripts/period_check.py`). The five tables built from the alignment show
a shift of one sign between alphabets (a goes to b, c, d, e, f) and steps of five within each (a b c d e to
b g m r x), which gives the rule above. Passage 1 decoded with it gives the margin text except for a few signs and one
point where the copy has an extra letter ("gallett to" decodes "gallette to"). Passage 2 and the Amherst letter were
not decoded before the freeze.

**Phase.** Each Prideaux passage starts the count at its first sign. In the Amherst letter the count slips between
lines and once inside a line (page 458 line 4): a sign was dropped or added by Amherst, his secretary or the copyist.
The decryption therefore takes the phase of each line separately (`phases_amherst_1759-06-29.tsv`), chosen by
English-word coverage, which is the frozen variant V3 of test 2. The one change inside a line was chosen the same way,
after the test, and is not covered by it.

## Held-out tests: both passed (registered result)

Files in `verification/` (see its README). The protocol, the rule, the two blind transcriptions merged with every
disagreement left as `?`, the margin text of passage 2 and the word list were frozen; the manifest's hash was stamped
by FreeTSA (RFC 3161) at 07:10:49 UTC on 3 Dec 2026; one run followed. The freeze was not posted to issue #1023; the
order rests on the token and on our record.

- **Test 1, Prideaux passage 2 against its margin decipherment** (held out: not used to build the rule). Score =
  1 - edit distance / length of the margin text, letters only. Phase 0 (fixed in advance): **0.891**; pass mark 0.85;
  best of 1,000 shuffled ciphertexts, each given its best phase, 0.164. **Passed.**
- **Test 2, the Amherst letter** (no decipherment known). Score = share of decoded letters covered by words of three
  or more letters from the frozen word list, best of three pre-registered variants (V1 count continuous over the whole
  letter, V2 count restarting at each word group, V3 phase chosen per line). V3: **0.814**; pass mark 0.75; best of
  200 shuffled ciphertexts given the same choice 0.271. **Passed.** (V1 at best 0.535, V2 at best 0.277.)

The answer to test 1 was on the page (the margin) but had not been compared with a decode before the run. Test 2 shows
that the rule turns the letter into English; it does not check single words. The word list was built from the Pitt
correspondence and Doughty's volume 6, which do not contain this letter. Rerun of `run_tests.py`: same output.

## Transcription

Two AI readers transcribed pages 409, 410, 457 and 458 blind (`transcriptions/blind_A/`, `blind_B/`, each with its
NOTES of letter shapes and doubts). On their first choices they agree on 1,308 of 1,326 signs (443 of 445 on pages
409-410, 865 of 881 on pages 457-458; A counted 1,326, B 1,324; `python -I transcriptions/apply_settled.py --counts`).
The 18 places where they differ (`transcriptions/DISAGREEMENTS.tsv`: 14 single signs, 3 signs one reader has and the
other lacks, and one "t i" against "h") were settled on the image by a third agent that had seen neither the key nor any decode
(`transcriptions/SETTLED.tsv`: 10 sure, 8 probable; q has a straight pointed tail, g a narrow hollow loop). The tests
ran on the unsettled merge; the decryptions and the reading use the settled text (`transcriptions/settled_*.txt`,
made by `transcriptions/apply_settled.py`). After the tests, each settled doubt was decoded both ways with the key: at
D6 (457 l5) and D7 (457 l6) the reading one blind reader gave decodes to "secure" and "Fort" where the settler's
probable reading gives "securo" and "cort", so those two were changed (`transcriptions/DECODE_CHANGES.tsv`; this uses
the key, so it is not blind). At D16 (458 l7) g would turn "ye" into "be", but the settler called q sure; q is kept.
The readers had also marked 29 signs as doubtful (`x?`) or with a second choice (`x|y`) that the merge did not carry
(`transcriptions/DOUBTS_SECOND.tsv`, E1-E29). A further agent, again without the key or any decode, settled them on the
image (`transcriptions/SETTLED2.tsv`: 7 sure, 22 probable). Two differ from the first reading and were applied: E18
(457 l14, g for q; the decode moves from "nueyec" to "queyec") and E29 (458 l8, & for x; "de&ond" to "de&end"). At
E16 (457 l1) and E19 (457 l17) a reader's second choice would give "rangers" and "saw", but the settler read the first
choice (probable), and it is kept. Plain items the copyist wrote inside the cipher ("21st", "&ca:", a raised
"t" over a colon after "gcxy" on page 457 line 2) are not cipher signs and are left out.

## The reading

`reading_prideaux_1759-06-08.txt` and `reading_amherst_1759-06-29.txt`; word by word `words_amherst_1759-06-29.tsv`.

**Prideaux, 8 June 1759** (read from the existing decipherment). A prisoner taken at Oswegatchie reports thirty pieces
of cannon sent to Niagara on the snow (a two-masted vessel), thirty batteaus of provisions, two armed sloops on the
lake, 300 men at Fort Frontenac, La Galette to be destroyed on the British approach, and an island being fortified at
the rapids; and Prideaux's own captured express "discovers my true design", the taking of the other howitzer from Fort
Stanwix for the attempt on Niagara. The decode with the rebuilt rule agrees with the margin text in 84 of its 104
words; every difference is one or two signs (`gloss_compare_prideaux_1759-06-08.tsv`, `scripts/compare_gloss.py`).

**Amherst, 29 June 1759** (key recovered from adjacent plaintext). Amherst marched to Lake George on the 21st with the
Rangers, the light infantry, the grenadiers, three battalions of regulars and five of provincials, and is bringing up
batteaus, whaleboats and stores to cross the lake as soon as he can. Captain Robert Stobo and Lieutenant Stevens,
prisoners at Quebec, escaped on 1 May with three others and a canoe; seven days later they saw a fleet of fourteen
ships, which must be the one Bougainville came with; they took a sloop and a schooner and reached Louisbourg. They
report that the French lacked provisions and that their whole force had marched to St John's, to be ready equally for
Quebec, Montreal and Ticonderoga. "By this time they will be assured the siege is to be carryed on and try to defend
both places. This will stop them from sending a man your way and will make us masters, I hope, of all Canada."

The siege is Wolfe's siege of Quebec: his army landed on the Île d'Orléans on 27 June 1759. Stobo went on from
Louisbourg to join Wolfe (Amherst's Journal, below). On 7 Aug 1759 Amherst wrote to Wolfe that his brother had "taken
away my Cypher for Col. Williamson [Wolfe's commander of artillery] ... as I purposed to write to you by that"
(Doughty and Parmelee, The Siege of Quebec, vol. 6, 1901; the copy is on this reel at images 729-731). So Amherst gave
ciphers to his separate commanders that summer; the Williamson cipher itself has not been found.

**The same news in clear.** The Journal of Jeffery Amherst, ed. J. Clarence Webster (1931), pp. 127-128, entry of 26
June 1759: "... Br. Whitmore with the information of Capt. Stobo and Lt. Stevens had made their escape from Quebec on the
first of May and as they saw a fleet of fourteen ships seven days after they left Quebec, they certainly were the
fleet that Monsr. Bouguainville arrived with on the 11th of May ... These gentlemen arrived at Louisburg and Br.
Whitmore very wisely sent them after Mr. Wolfe." The entry of 21 June (pp. 123-124) lists the Rangers, Gage's light infantry, the
regiments' light infantry, the regulars and the provincials on the march. These fit the reading; they are not a copy
of the letter.

## Counts

`scripts/words.py`: 203 cipher words in the Amherst letter (a word run into one group with others is counted as its
words; a word split over two groups once; the catchword at the foot of page 457 once). 180 decode to the word as
written, with the writer's spellings (cannoe, carryed, Bouquainuille, Tionderoga, Saint Iohns). 23 are holes: 19 that
are one or two signs from the word the sense wants (Rangers, light, grenadiers, provincials, Edward, that, Quebec, May,
prisoners, safe, much, whole, marched, this, will, be, defend, "a", and the "saw" of "dayssuw"), and
4 with no word (after "light", before "of fourteen", after "must", and "ull"). The "they" the reading supplies before
"saw" is not in the cipher and is not counted. Read share 180/203 = 0.887: read in part, under the 95% bar.

Prideaux's letter is read from the decipherment of the time: 104 words, no holes. They are not counted as ours.

## Which readings rest on one model reader

The margin decipherments were read from the images by the orchestrating agent alone (`gloss_prideaux_1759-06-08.txt`).
The holes [?infantry], [?fleet] and [?be] are supplied from the sense and the Journal, not from the cipher.
Everything else rests on two blind transcriptions and two blind settlers.

## Transcription doubts

- `q | g` (409 l12) - read: q; checked: image (settler, probable), decode (passage 1 margin text unaffected), transcription (readers A q, B g).
- `& | r` (410 l8) - read: r; checked: image (sure, the sign is a small cross close to the &), decode (r gives the n of "niaaara", margin "Niagara", where & gives "eiaaara", so the decode is the stronger argument), transcription (A &|r, B r).
- `q | g` (457 l2, twice) - read: g, g; checked: image (sure), decode (both in garbled groups; no word either way), transcription (A q, B g).
- raised `t` over a colon (457 l2) - read: abbreviation mark, not a sign; checked: image (sure, same form as "21st:" and "&ca:"), decode (it ends a line; the next line reads "of regulars" with or without it, as each line takes its own phase), transcription (A t?, B plain item).
- `& | x` (457 l5) - read: & ; checked: image (settler x, probable), decode (& gives "secure", x "securo"), transcription (A &, B x).
- `q | g` (457 l6) - read: g; checked: image (settler q, probable), decode (g gives "Fort", q "cort"), transcription (A q|g, B g).
- `t | r` (457 l10) - read: r; checked: image (sure), decode (r gives "shall", t "ssall"), transcription (A t, B r).
- `q | g` (457 l10, l17, l18) - read: g, g, g; checked: image (sure), decode (g gives "all", "after", "which"), transcription (A q or q|g, B g).
- `n | u` (458 l2) - read: u; checked: image (sure), decode (u gives "to"), transcription (A n|u, B u).
- `i` only in reader A (458 l5) and only in reader B (458 l11) - read: no letter (a dot); checked: image (probable), decode (without it the lines read "they declare", "Canada"), transcription.
- `t i | h` (458 l6) - read: t i; checked: image (probable), decode (in "tionderoga"), transcription (A t i, B h?).
- `q | g` (458 l7, twice) - read: q, q; checked: image (sure and probable), decode (the second as g would give "be" for "ye"), transcription (A g, g|q; B q, q).
- `c | e` (458 l10) - read: e; checked: image (probable), decode (e gives "masters", c "musters"), transcription (A c|e, B e).
- E1-E29 (`transcriptions/DOUBTS_SECOND.tsv`: 29 signs marked `x?` or `x|y` by a reader, on all four pages) - read: as `transcriptions/SETTLED2.tsv` (7 sure, 22 probable); checked: image (blind settler), decode (E18 g at 457 l14 moves "nueyec" to "queyec" and E29 & at 458 l8 "de&ond" to "de&end", both still one sign from Quebec and defend; at E16 457 l1 `x|&`, & would give "rangers" and at E19 457 l17 `c|e`, e would give "saw", but the settler read x and c (probable), so "rangors" and "suw" stay holes; the rest change no word), transcription (both readers).
- The 19 one- and two-sign slips under Counts (words one or two signs off the word the sense wants) - read: kept as holes, not as words; checked: image (at two of them, E16 and E19, a reader's second choice would remove the slip, as above, and at the other 17 no reader offered another sign), decode (each hole retried at all five phases and with a phase change at every sign, `scripts/retry_phases.py`), transcription (both readers). Whether they are Amherst's, his secretary's or the copyist's needs the 1759 manuscript.

## Remaining gaps

- The 23 holes of the Amherst letter (19 words one or two signs off, 4 without a word) - blocker: needs-physical-access; at 17 of the 19 slips no reader saw another sign on the film (at E16 and E19 a second choice would give "Rangers" and "saw"); the 1759 original at Kew (WO 34/46B pp. 309-310) would show whether they are the copyist's, and a clear copy may be in WO 34/80 (Amherst's outgoing letters, not online).

## Escalation

- [x] siblings: the leaves next to both letters opened (images 408-411, 445-459: the Prideaux run of May-July 1759), the rest of WO 34/46B (images 200-733) and vols 47, 21, 38 and part of 43 paged at reading size for other letters in this cipher: none.
- [x] clear-pages: the copy of 29 June carries no decipherment; the copy before it (image 456) is a different letter; no clear copy of 29 June in WO 34/46B or vol. 23; WO 34/80 is not online.
- [x] known-keys: the only key of this correspondence is the rule rebuilt here; Amherst's "Cypher for Col. Williamson" was looked for and not found.
- [x] print: Doughty and Parmelee vols 1-6, Kimball's Correspondence of William Pitt, Amherst's Journal (Webster 1931), the Johnson Papers vols 1-3 and 11, the Bouquet papers, Knox, HMC Townshend and Stopford-Sackville searched as text; the Journal gives the news in clear, no edition prints the letter.
- [x] key-rebuild: the rule is complete (all 25 signs of all five alphabets follow from it); nothing to extend.
- [x] retry: every hole retried with the rule: each line at all five phases, each line with one phase change at every sign (`scripts/retry_phases.py`, which reproduces `phases_amherst_1759-06-29.tsv`; one change adopted, page 458 line 4), and every doubtful sign both ways (D1-D18 and E1-E29; two changed by the decode, D6 and D7, two by the blind second settlement, E18 and E29); the 23 holes stay.

## Untried

- Amherst's "Cypher for Col. Williamson" (7 Aug 1759), meant for writing to Wolfe: not in the volumes paged.
- WO 34 volumes not on Canadiana (63 onwards, including 80-85: Williamson, letter books), and on the reels online:
  vol. 48 from image 1182, 49, 46A (Gage), Whitmore (vols 17-18), Murray (1-4), Johnson (39), Stanwix (45).
- Sir William Johnson, who took over at Niagara when Prideaux was killed, may have held the cipher: The Papers of Sir
  William Johnson were searched as text for "cypher" (vols 1-3 and 11 only), with no hit.

## Prior work

- No reading of this cipher was found: not in the repository (`known.py` on Prideaux, Stobo, Amherst, WO 34; no
  catalogue entry, no claim on issue #542, no open pull request, 3 Dec 2026), not in print (Internet Archive full text
  of Doughty and Parmelee vols 1-6, Kimball's Correspondence of William Pitt, Amherst's Journal, the Johnson and Bouquet
  papers, Knox; phrase searches for "Stobo and Stevens"), and not on the 29 June copy.
- The 8 June passages were deciphered at the time, by an unnamed hand on the original, presumably at Amherst's
  headquarters.
- WO 34/80 unchecked (above).

## Images

Library and Archives Canada, MG 13, WO 34, reel C-12845, on Canadiana Heritage (https://heritage.canadiana.ca/view/oocihm.lac_reel_c12845),
images 409-410 and 456-458:
https://heritage.canadiana.ca/view/oocihm.lac_reel_c12845/409 , /410 , /456 , /457 , /458 . The images were fetched
from the public viewer. No image is in this folder.

## Files

- `NOTES.md`, `profile.json`
- `key.tsv`: the five alphabets; `scripts/decode.py`: the rule (identical to `verification/decode.py`)
- `transcription_prideaux_1759-06-08.txt`, `transcription_amherst_1759-06-29.txt`: the settled transcription, one file per letter (written by `transcriptions/apply_settled.py`)
- `transcriptions/`: blind readings A and B, `DISAGREEMENTS.tsv`, `SETTLED.tsv`, `apply_settled.py`, `settled_p0409.txt`, `settled_p0410.txt`, `settled_p0457.txt`, `settled_p0458.txt`
- `decryption_prideaux_1759-06-08.txt`, `decryption_amherst_1759-06-29.txt`: unedited output of `scripts/mk_decryption.py`
- `phases_amherst_1759-06-29.tsv`: the phase of each line of the Amherst letter (`scripts/retry_phases.py`)
- `transcriptions/DECODE_CHANGES.tsv`: the two settled signs changed with the help of the decode
- `transcriptions/DOUBTS_SECOND.tsv`, `SETTLED2.tsv`: the readers' other doubtful signs and their blind settlement
- `scripts/period_check.py`: the period count that led to the rule
- `gloss_prideaux_1759-06-08.txt`, `gloss_compare_prideaux_1759-06-08.tsv` (`scripts/compare_gloss.py`)
- `reading_prideaux_1759-06-08.txt`, `reading_amherst_1759-06-29.txt`, `words_amherst_1759-06-29.tsv` (`scripts/words.py`)
- `verification/`: protocol, frozen files, manifest, FreeTSA token, result

Run order, from the repository root, each with `python -I`: `targets/amherst1759/transcriptions/apply_settled.py`,
`targets/amherst1759/scripts/retry_phases.py` (prints; about a minute), `targets/amherst1759/scripts/mk_decryption.py`,
`targets/amherst1759/scripts/words.py`,
`targets/amherst1759/scripts/compare_gloss.py`.
