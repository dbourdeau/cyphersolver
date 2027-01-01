# devonport1915: the Admiral at Devonport to homeward-bound British ships, 10 March 1915

Status: read in part, 21 of 27 words (77.8%). The rest is damaged in the only copy. Blocked.
Contributed by Andrew Sabo (issue #5456, December 2026). Catalogue 3516, "listed as undeciphered by the WWI Cipher Repository".
Method: key recovered from ciphertext-only.

Class since 1 Jan 2027: **read (at least 75% of the cipher words)**, by the thresholds of README Conventions; the counts are unchanged. Lines that cite the 95% bar are older.

[Reading](reading.md) · [English](translation.md) · [key](key.tsv) · [word by word](words.tsv) · [check](decode.py) · [replay](replay.py) · [page](../../docs/devonport1915.html)

## The message

US National Archives, RG 242, T1022, roll 1173 (NAID 336913884), [frame 177](https://catalog.archives.gov/id/336913884?objectPage=177), sheet 146. A typed German copy: the Lloydhalle wireless station at Geestemünde took the signal on 10 March 1915 at 11.15 pm on the 600 m wave.
Its clear head: from "Gld (Küstenstation Lisard)" to "Mst (Dampfer Tarquah)", "to all homeward bound british ships. Landsend following. from admiral. devonport. begins."
In the margin the German staff asks whether it can be deciphered with the new key; the answer of 16 March is that it can not.

> Navigation lights [normal] as far as Deal. Pilots compulsory from Deal to Great Yarmouth, including Thames, and [they] are [station] [at] [Deal] instead of St Helens. [?]

## The key

Vigenère, key BDEDE: the letters are moved on by 1, 3, 4, 3, 4 places in turn, without a break at the groups. 22 groups, 130 letters.

## The join

The groups *hwpul* and *quegi* have five letters instead of six. After them the key is two places ahead, so each has lost a letter. The contributor left the words here open. In the review the lost letters were tried in each place:

| received | with the key | proposed | what went wrong |
|---|---|---|---|
| u k i d | t h e a | they | Morse b taken as d |
| e s h | a r e | are | nothing |
| w [ ] p u l q? | s ? l t i n | station | a w lost beside a w; one wrong letter; one letter of *quegi* lost |
| u e | (changed round) | at | *eu* sent, *ue* received |
| g i b p | d e y l | Deal | Morse d taken as b |

So: "and they are station at Deal instead of St Helens". It fits the notice, which puts the pilot steamers off Deal Pier and closes the station at St. Helens. It is a repair, not a reading: these four words count as holes. *Normal* has one wrong letter too.

## Evidence

- A search for the best key of each length from 1 to 8, on the 16 sound groups with an English letter model, gives BDEDE (-4.90 a letter; the next length -7.21). The best of 20 shuffled copies gets -7.65.
- The notice of the Hydrographer of 8 March 1915, printed again in the [New Zealand Gazette 1915, no. 64, p. 1763](https://gazette.howison.co.nz/nzg/1915/issue/64/page/1763), has the same orders: the lights between Selsea Bill and Deal as before the war; pilots compulsory between the Downs and Great Yarmouth from 10 March; the pilot station at St. Helens closed.

## What was checked

- The scan was opened at the National Archives. All 22 groups agree with the contributed copy (AI agent).
- The key was run over all the letters by script (decode.py --check).
- The page of the New Zealand Gazette was opened and has the points above.
- The WWI Cipher Repository was not opened. No person has checked the reading.

## Transcription doubts

- shewcb, fifth letter - read: c; checked: image (the type is worn and could be e), decode gives y of Yarmouth only with c.

## Remaining gaps

- they, station, at, Deal: letters lost or wrong in the received copy - blocker: illegible
- the last group, vvzkmz - blocker: illegible

## Escalation

- [x] siblings: none known with this key.
- [x] clear-pages: none; the sheet has only the clear head.
- [x] known-keys: not needed.
- [x] print: the notice of 8 March 1915.
- [x] key-rebuild: done.
- [x] retry: the join was worked over in the review.

## Credit

Andrew Sabo, checked by a Claude agent (issue #5456). The join: proposed in the review by an AI agent.
