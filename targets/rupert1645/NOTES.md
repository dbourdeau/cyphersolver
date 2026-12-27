# Charles I (Oxford) to Prince Rupert, 29 April 1645 — BL Add MS 18983 f. 14 — DECODE R4921 — NOTES

Status: read. Session 2026-09-21. Catalogue entry "King Charles I (Oxford) to Prince Rupert".

**Verdict: READ.** The cipher is the same system as the Henrietta Maria / Charles I key that George Lasry
reconstructed on DECODE as "TNA SP106-5" (on record R929, SP 106/10 f. 247, Jan 1646): a homophonic alphabet on
1–80 and a nomenclator of letter+digit groups (n1 = to, n3 = the, a1 = and, c5 = for, h1 = no, p6 = which ...).
Applied without change, it reads the King's letter at once. No decipherment was found in print. Warburton
(*Memoirs of Prince Rupert*, 1849, vol. 3) prints the Digby letters of 27 and 30 April on the same subject but not this one,
and neither Bromley (1787) nor a web search turned one up. DECODE marks the record Non-decrypted.

## Document

One page, holograph, clear opening and close, cipher in between (≈300 groups). "Duplicate" top right. The
endorsement on the dorse reads "From the King, Oxford Ap. 29 1645, Cypher". Transcription: `transcription.txt`
(from DECODE image IMG_R4921_I28579_P1; images git-ignored in `img/`).

## How it was found

1. The Richmond cipher of the sibling R4922 (31 July 1645, "This is in the D. of Richmond's Cypher", interlined)
   uses letter values above 100, which ours never does, so it was ruled out.
2. The Digby key R8724 (Digby–Walsingham) and the list of ciphers in Digby's papers (R8627) were checked: not this one.
3. R9116 (BL Add MS 32256 f. 5, "King Charles I to the Queen, Oxford 1642") is a period frequency tally in exactly
   this format (a1, d4, h3, k1, n5 ...). That pointed to the King–Queen family, and Lasry's SP106-5 key fitted.
4. A ciphertext-only homophonic anneal (`solve.py`, en-1640s) had earlier failed to converge (4 runs, no agreement).

## Reading (`reading.md`)

The reading below uses the key of the time, the "King's Cipher" (Oxford, Bodleian Libraries, MS. Carte 194, ff. 12v-13r; Michael Webb's
transcription, `targets/rupert/carte194/key_carte194.tsv`), proposed by warrofua with Anthropic Claude (issue #4025, 25 Dec 2026). Lasry's SP106-5 is the
same key; it differs at two letters, 5 (d, not e) and 21 (b, not g).

> I very much like your opinion **but for the present know not how to follow it until I have force enough to convoy, and
> draught horses enough to transport my artillery to [you]; to which end** I have **sent for Goring, who** I **hope may** (yet
> will **not warrant to be able to**) **do both.** But what **he can not, if you do not supply, all our designs [may] be in
> [dis]**order, **wherefore I desire you to prepare speedily for my assistance, that in case I can not bring my train of
> artillery to you, [you] may come** & **fetch it**, assuring you that **no time shall be lost, or pains spared, for doing of
> this otherwise, if it be possible**, upon the word of your loving uncle & most faithful friend, Charles R.

Values taken straight from the key: 211 have, 186 force, 214 horse, 98 artillery, c1 end, d4 he, 376 supply, 148 design, 327 prepare, 412 war(-ant), e4 if,
k4 or, 5 d, 21 b, h1 no. b1 (copied as 61) = but: found in the review from the image on the page, where b and 6 have one shape.

Count (26 Dec 2026): 104 cipher words, 99 whole (95.2%). The five holes: "enough" (15 4), "you" (o1 44 77), "may" (03), "[dis]order", "you" (68 4 | 75). This
takes 95 = g5 (three times), 93 = g3 (twice) and 05 = o5 as one shape for letter and figure, as b and 6 are on the image. These six places have not been seen
on the image; if they are counted as holes too, it is 93 of 104 (89.4%).

Sense: the King, at Oxford and hemmed in by Cromwell's raids, cannot move his train (artillery) to Rupert without
horses and a convoy. He has sent for Goring and asks Rupert to march quickly to fetch it. This agrees with Digby's
letters of 27 and 30 April (Warburton iii 77–81) and with Rupert's march on Oxford in early May, which led to Naseby.

## Open

- The six groups 95 (three times), 93 (twice) and 05, and the groups 03, o1, 15 4 and 68 4: a look at the DECODE R4921 image would settle them (g5, g3, o5, g3 ...).
- Cipher line 2, fourth group: h1, seen on the image crop of the page on 26 Dec 2026. Two of three AI readers had read h1 on 11 Dec 2026 (issue #1918). "Know no-t how to
  follow it". The struck sign at the end of cipher line 1 is also on the crop; it does not change the reading.

## Corrections

- 26 Dec 2026 (issue #4025): the reading was redone with MS. Carte 194. "[376] all our [148]s be in order: therefore ... [march, 327]" became "supply, all our designs
  may be in disorder: wherefore ... prepare"; "may" (three times) and "otherwise" had dropped out. "61" is b1, "but". The statement below that "may" has no group is out
  of date: 93 is g3, may.
- 30 Sept 2026: "you may come and fetch it" is now printed "you [may] come and fetch it". The check was prompted
  by an outside reading of the groups `68 4 | 75 86 93 11 44 26 3 e5 8 4 80 12 40 83 f2` with the key, which gives
  y-e-u [86][93] c-o-m-e IN f-e-t-c-h [83] IT. It was verified on the key (Lasry's SP106-5, R929) and on the
  image (`img/p1.jpg` in the rupert1645 worktree):
  - "you": 68 4 75 is y-e-u. The 4 stands at the torn right edge of the line, so it is probably 45 (o) with the 5
    lost.
  - "may": 86 and 93 are outside the key. Elsewhere they stand at phrase ends (86 after "to you", 93 after "I hope"),
    so "may" has no group and is supplied (the key's "may" is g3).
  - "and": the sign transcribed e5 (in) is not a cipher group. It is the King's clear "&", large and looped, the same
    form as in "friday & sonday" and "Oncle & most". His three other e5 groups (before "order", in "that in case",
    in "doing") are small "e5" with a flagged 5. `transcription.txt` now has "[&]" there, and `ciphertext.txt`
    drops the group: 304 tokens, 102 distinct.
  - The reading's "and" stands, as the King's own word. fraction_read is unchanged at 0.95 (289 of 304; 0.85 if
    groups 81-98 count unread).
