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

## Places of open groups, 30 December 2026, evening

The contributor used the letter order to place the open groups of messages 31 to 34: [places.tsv](places.tsv). These are places in the book, **not readings**; no group has a new value and no message is deciphered.

- Made again in the review by script: each group falls between the words that the contributor names. Most of the neighbours are weaker values, seen in one message only.
- *Message 31*: *mdeg* falls between Einfahrt and eingetroffen, where *eingelaufen* would stand. It is also the last group of No. 3, whose clear text is "U 33 Trapezunt eingelaufen" by the contributor. If that is right, 31 reports an arrival, and the clear text about UB-7 (*ausgelaufen*) speaks against the match. The match stays open.
- *Message 34*: *yübt* and *mkyz* fall where *soll* and *gestern* would stand, both words of the clear text. *töpw*, *mcpw*, *möxw* and *mapv* fall on no word of it.
- *Messages 32 and 33*: nothing falls on a known text.
- The d of *mdeg* was read in the review on 31 December on frames 55 (No. 3) and 60 (message 31) at full size, so *mheg* can be dropped.
- Tarruck Wheeler, 31 December 2026 (issue #5179), not checked here: *mggv* in `words_weak.tsv` should be *mgqv* (frame 65), and its number 640 is not in the diary text of frame 27, so the value has no support. New idea: the groups *fva?*, *mna?* and *lbj?* stand for a full stop, comma or colon; by the contributor's matching all 19 places fall on a break in the diary text, but the pattern was found in the same messages.
- **Punctuation idea, tested for position on 1 January 2027.** The contributor listed 14 places in seven messages; our files have four more (*fvai* near the end of Breslau 6, *lbjü* in Breslau 7, *fväy* and *mnää* in Breslau 9), and two stand in messages we do not hold in full (Breslau 10; *fväy* before *pgnc* in No. 6 of frame 58). None of the 18 stands inside a phrase that the other values fix. With the groups put at random places in the same messages, about 9 of the 14 would avoid such phrases, and all 14 do so about once in 600 tries (18 of 18: about once in 1,900). Where the groups on both sides have a value, all five of the 14 stand on a break. So the position is not chance. **It is not a value**: the test does not tell a stop from a comma, or from a small word that stands between phrases; most breaks in the diary text have no such group; the phrases were marked by a reviewer who knew the idea; and *fväy* in No. 6 stands before the first word of the text. With the letters that George Lasry's groups give, the three families would be *old?*, *aid?* and *ckp?* in the FVB: the book itself can settle it. No value was added.
- **Full diary texts for the punctuation idea, 2 January 2027** (Tarruck Wheeler, issue #5179; war diary of S.M.S. Breslau, roll 380, NAID 336158224; his copy, the frames were not opened in the review):
  - *Breslau 6* (frame 26, right page): "10 h Vm. Q.1903 d, Kurs 225°. Feind aus Sicht gekommen, halte nicht für ausgeschlossen, daß er Fahrt nach Trapezunt wieder aufgenommen. Einlaufen Westeinfahrt beabsichtigt, Feuer Karaburnu voraussichtlich 12 h mitternachts, Sperrbeleuchtung 2,30 h Vm. benötigt. Erbitte nachmittags Mitteilung über feindl. Streitkräfte vor Einfahrt. Alles wohl. „Breslau“."
  - *Breslau 7* (frame 26, right page): "Bei Beschießung russ. Stellung durch Geschützfeuer versenkt bewaffneten Ölvorratsdampfer etwa 800 t. Abends durch Sprengung in Q.1185 b. Segler 108 t. Ladung Heu, Salz, habe an Bord Besatzung. „Breslau“."
  - *Breslau 9* (frame 27, left page): "Für Kawak: Bitte Feuer u. Sperrbeleuchtung um 1 Stunde früher anstellen als erbeten. Also um 12 h mitternachts, 1,30 u. 2 h V. „Breslau“."
  - With these texts all eight places (*lbjy*, *mnat*, *mnaö*, *mnay*, *fvai* in Breslau 6; *lbjü* in Breslau 7; *fväy*, *mnää* in Breslau 9) fall on a printed mark. But one family stands at different marks: *mna?* at a comma and at full stops, *fva?* at a full stop and, with *fväy*, at a colon. Many printed marks have no group, and *fväy* in No. 6 stays unexplained. The alignment uses the contributor's own word values, many of them seen in one message only. No value was added and nothing is counted; he asks for none. The table of the FVB can settle it, and we hold none. The random control was not repeated with the full texts.
- *mdev* stands in Breslau 4 and in the 0325 message (frame 67). *einlaufen* for it is only a proposal. Against it: by the contributor's reading the diary text of Breslau 6 has *einlaufen* too, but Breslau 6 has no *mdev*; between *btkz* and *btoö* stand *gvba* and *mdrv*. No other message with a clear text has *mdev* or *mdeg*. No value was added and nothing is counted.
- With *tkuc* the contributor now puts q before u. The pairs that stay wrong are the two of *von*, and Sure against Trapezunt and Breslau against Goeben, which our test leaves out because they are names.

Not checked: the other groups on the scans, frames 24, 26, 27, 58, 62 and 66, and frame 61 (r or w in *mdrv*).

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

## Readings on ww1ciphers.com, from George Lasry's requests of 31 December 2026

His records are copied into [ww1ciphers_lasry.md](ww1ciphers_lasry.md) with their credit lines. Measure: `research/ww1ciphers_lasry_2026-12-31/measure.py`.

- [Station SF to Station AU, 4 April 1916](https://www.ww1ciphers.com/m/8156) (his count: 9 of 11 (deciphered)). George Lasry identifies the four-letter groups as the naval FVB (Funkspruchverkehrsbuch) under a letter substitution. We hold no copy of the FVB or of the substitution, so his groups cannot be replayed here; the identification is credited and the state is kept.
- [Station OX to Station UX, 4 April 1916](https://www.ww1ciphers.com/m/8161) (his count: 10 of 15). George Lasry identifies the four-letter groups as the naval FVB (Funkspruchverkehrsbuch) under a letter substitution. We hold no copy of the FVB or of the substitution, so his groups cannot be replayed here; the identification is credited and the state is kept.
- [Station DÄ to Station OL, 4 April 1916](https://www.ww1ciphers.com/m/8164) (his count: 7 of 8 (deciphered)). George Lasry identifies the four-letter groups as the naval FVB (Funkspruchverkehrsbuch) under a letter substitution. We hold no copy of the FVB or of the substitution, so his groups cannot be replayed here; the identification is credited and the state is kept.
- [Station DÄ to Station OL, 4 April 1916](https://www.ww1ciphers.com/m/8165) (his count: 7 of 12). George Lasry identifies the four-letter groups as the naval FVB (Funkspruchverkehrsbuch) under a letter substitution. We hold no copy of the FVB or of the substitution, so his groups cannot be replayed here; the identification is credited and the state is kept.

## Readings on ww1ciphers.com, from George Lasry's requests of 2 January 2027

His records are copied into [ww1ciphers_lasry.md](ww1ciphers_lasry.md) with their credit lines. Measure: `research/ww1ciphers_lasry_2027-01-02/measure27.py`.

- [Station OX to Station UX, 4 April 1916](https://www.ww1ciphers.com/m/8161). 100% of the words of his text stand without brackets. Not measured against our own text: there is none of this message, or it does not align. State kept.
- [Station DÄ to Station OL, 4 April 1916](https://www.ww1ciphers.com/m/8164). 100% of the words of his text stand without brackets. Not measured against our own text: there is none of this message, or it does not align. State kept.
- [Station DÄ to Station OL, 4 April 1916](https://www.ww1ciphers.com/m/8165). 100% of the words of his text stand without brackets. Not measured against our own text: there is none of this message, or it does not align. State kept.
