# breslau1916: clear texts for messages in the four-letter code of the Breslau log, 4 April 1916

Status: in progress

Catalogue entries 12006 (four messages in a four-letter code) and 12008 (three messages in a system that is not determined). Both stay open. NARA, RG 242, T1022, roll 380 (NAID 336158224), wireless log of S.M.S. Breslau.

**No message is deciphered.** Tarruck Wheeler found clear texts that may belong to two of the four messages of 12006 (32 and 34) and to one of 12008 (29); a third match, for message 31, is open. They stand in the war diary of the Mittelmeer-Division, T1022 roll 185 (NAID 336016970), frames 214 to 216. See `matches.tsv`. The diary may have shortened the texts, so they are given for each message, not group by group.

- Message 34 (to Sunguldak, the steamer Patmos): strong.
- Message 31 (from Varna, UB-7 has sailed): open. The contributor withdrew it on 30 December 2026 and then asked to keep it open: *mifb* stands where April should be and *öfsi* is an evening hour. Against it, its first group, *mcxr*, stands for *Dampfer* in other messages, and the UB-7 text has no steamer.
- Message 29 (from Varna, the handover trip; catalogue 12008): likely. Message 28 of the same day is a rival.
- Message 32 (to Breslau, the pilot steamer Gairet): possible. The message has *äboä äboä* and the clear text has no double word.
- Message 33 has no clear text. It shares *mäbo* with two messages about seaplane 240, and *mflq* with message 34.

Messages 29 and 31 to 34 are not in one code: 29 has five-letter groups. It is kept here only because the clear text was found in the same diary.

## Group values that known texts support (four-letter code)

| Group | Value | Support |
|---|---|---|
| oaln | Breslau | messages 0920 and 0100, and 5 April, 2.45 am (frame 67) |
| olvd | Göben | message 1055 (3 April) and frame 67 |
| gezä | Bujukdere | twice on frame 67 |
| äf.., öf.. | hours: third letter x = morning, s = afternoon | äfxa 5 am, äfxn 7 am, öfxd 10 am, äfxm and öfxm 3 am, öfsm 3 pm, äfst 4 pm |
| lcoe | 15 minutes | three messages |

These are the contributor's values. In the review the hours and *mäbo* were compared with the held messages that have a clear text: they hold. *äfpv*, *äfpn* and *äfpq* stand in the message with 1.00, 1.15 and 2.30 am, so the third letter p also marks early hours. *oaln*, *olvd* and *gezä* were not checked, and frame 67 was not opened.

## Word list and letter order, 30 December 2026

By Tarruck Wheeler with an AI model (issue #5179), checked in part by an AI agent in the review. No person has checked it. **No message is deciphered by it.** The rebuild of the code is held for the contributor.

- [words38.tsv](words38.tsv): 38 groups, each in two or more messages whose clear text has the word. [words_weak.tsv](words_weak.tsv): 109 weaker values.
- **The code book is alphabetical**, under one mixed order of the letters: r m t l a y ö i ä n e b v c s g f q d j z o h u p ü x k (contributor). So a group's place narrows its word.

Checked:

- *Against the held transcription* (`research/hunt_2026-12-22/nara_242`): of 87 places that the list names in messages we hold, 80 have the group letter for letter. The other seven are the doubtful ones he marks, and jevn for jövn in No. 1.
- *On the scans*, frames 52, 62, 64 and 65: *yofn* is plain in No. 1 and in B7. *mvyt* is plain in B8. *gicp* in B7 may be c or e (gicp or giep).
- *The letter order* ([order_test.py](order_test.py)): 23 words, 252 pairs; posted order: wrong pairs 2; best order found for the real list: wrong pairs 0; best order found for 25 shuffled lists: wrong pairs, least 37 middle 59. So the order is not made by the fitting. The posted order breaks 2 pairs of this test: *von* (näca) stands after *vor* and *voraussichtlich*. *in Ordnung* was taken as an entry under Ordnung, where its group stands.
- *Message 34*: the group posted as täuc is **tkuc** on frame 65; the k is plain. The value Lage then stands right after tkqc, Ladung, and tkvn, Kurs. It no longer goes against the order.
- *Message 32*: *äboä* does stand twice on frame 64. *ßol* does stand before *ingo* in 33 and 34.

Not checked: the 109 weaker values one by one, frames 53 to 61, 63, 66 and 67, and the contributor's own random tests. The text "U 33 hat versenkt ..." belongs to No. 1, not No. 2, by the contributor's reading of frame 22; that frame was not opened, and `held.json` still has it under No. 2.

## Checked in the review (29 December 2026)

An AI agent opened frames 214, 215 and 216 of roll 185 at the National Archives. All four clear texts and their times are there. The cipher groups were not read again on roll 380. The WWI Cipher Repository was not consulted. No person who reads German naval hands has checked this.

## Remaining gaps

- the code itself: most groups of messages 31 to 34 have no value - blocker: workable; held for the contributor; line up the remaining matches and the other messages of the log that have a clear text
- message 32: the double group - blocker: workable
- message 33: no clear text on frames 215 and 216 - blocker: workable; other diaries of the day
- messages 26 and 28 (12008) - blocker: no-key-material

## Escalation

- [x] siblings: the diaries of Breslau (roll 380, frames 21 to 27) and of the Mittelmeer-Division (roll 185).
- [ ] known-keys: naval code books of 1916 not tried.
- [ ] print: the deciphered lists of the WWI Cipher Repository were not consulted.
- [ ] key-rebuild: begun by the contributor: 38 words and a letter order (30 Dec 2026).

## Credit

Tarruck Wheeler, with an AI model: the clear texts and the matches (issue #5179).
