# Niccolò Campana to Lorenzo Pagni, Bologna, 22 November 1540 (ASF, Mediceo del Principato 347, c. 597r-v; part of catalogue 2337)

Status: read (19 of 20 cipher words, 95.0%; one word runs into the binding).

Contributed by Yassin En Naimi (GitHub yakinopilsindaco), issue #3013, 21 Dec 2026: transcription, key, reading and
translation, with AI agents (Gemini, Claude, Codex). Checked on the images here on 22 Dec 2026.

Licence: the transcription, key, reading and translation are Yassin En Naimi's, released under CC BY 4.0 in issue #3013. The archive's images are not covered: none is in this repository or on the site.

## Document

Archivio di Stato di Firenze (ASF), Mediceo del Principato (MdP) 347, c. 597r-v: Campana, an informant of Duke Cosimo I in
Bologna, to Lorenzo Pagni, the duke's secretary. The letter is mostly in clear. Two passages are in cipher: 10 words on the
recto and 10 on the verso. No decipherment stands on the leaf. Images: ASF online viewer (PAD),
347/1204_C_597_R and 347/1205_C_597_V, 2000 px, the largest size offered.

One catalogue entry, three ciphers. Issue #3013 covers four letters in three keys, so by the rule "one key, one entry" they are three folders: `delvezzo1539` (L1 and L4), `campana1540` (L2) and `delvezzo1541` (L3).

## Key

`key.tsv`: letters with one to five signs (vowels most), 6q = *che*, a cursive a = *zz*. It is not taken from this letter. It comes from
- MdP 341 c. 21r, Campana's letter of 14 November 1539 in the same cipher, against c. 22r, the same letter written out in clear at the time;
- MdP 351 c. 201v, Campana, Bologna, 16 May, with the decipherment written between the lines.

Every sign of this letter has a value from those pages.

## Count

Unit: one Italian word written in cipher. 20 words: *alla Mirandola, è per sapere tutto* (6), *che là si farà* (4), *il prio… di Roma* (4),
*el legato ha pastegiato* (4), *gran carezze* (2). 19 are given in full by the key. *prio[re]* is a hole. 79 signs, all with a value
(`decode.py`, `decryption.txt`). The short-text floor is not needed.

## Check on the images (22 Dec 2026)

An AI agent read the cipher signs from the image first and compared them with the contributor's text afterwards. All agree except two extra
figures in the contributor's text, corrected in `transcription.txt`; neither changes a word:

- recto, *farà*: 18 3 38 mp/, not 18 33 38 mp/ (33 is also a);
- verso, *legato*: 20 3 30 u, not 20 33 30 u.

The key was checked on the images of 341 cc. 21r and 22r and 351 c. 201v: 30 values were seen in place, including all the letters used here.
Statistical test (`python docs/_validate.py campana1540`): too short for a verdict (79 signs). It is not used as evidence.

## What it says

If Pagni's adversaries make any move against him, they will do it at Mirandola, and Pagni's "friend" will learn all that is done there. The prior of Rome has been in Bologna; the legate has had him at table four times and made much of him, and Campana could learn nothing more. The leaf gives no names for
the prior or the legate; the "friend" is only *l'amico di V.S.*, and the matter is put as a lawsuit (*la lite*), which may be cover language.
None of them was identified here.

The clear text was checked on the images after the cipher signs, on 22 Dec 2026, and two words of the submission were corrected: *ha facto* (not *ho*:
the word ends in the open a of "non ha" on the same page) and *intender* (not *retrar*: 341 c. 21r has the same abbreviation, written out as *intenderete* on c. 22r).

## Transcription doubts

- a for zz (v3, *carezze*) - read: zz; checked: image, decode; the sign is a cursive a, and the same word stands in 341 c. 21r against the clear copy
- 3 36 (r1, *Mirandola*) - read: a n; checked: image, decode; the figures run together as 38 3 36
- 3 (r2, *farà*) - read: a; checked: image, decode; the contributor had 33
- 3 (v2, *legato*) - read: a; checked: image, decode; the contributor had 33
- u and a cut stroke (v1, *prio…*) - read: o, then a cut figure that looks like 3 (38 = r would fit *prior*), not counted; checked: image, decode; the rest is in the binding, and the word is a hole

## Prior art

Catalogue vetting of 6 Nov 2026: DECODE, Tomokiyo's Cryptiana, Lasry's list, the printed inventory (Carteggio universale di Cosimo I, vol. I, "Parzialmente in cifra"), Desjardins III and web searches gave no decipherment. On 22 Dec 2026 the HCPortal AI register (local copy) has no entry for these writers or volumes, and one more web search found nothing. DECODE was not searched again. It holds key tables from the volume of Cosimo I's keys, 1536-1573 (ASFi_SIVol3; those of 1539-1546 are R6011-R6027, R6321 and R6712); whether Campana's key is among them has not been checked, and the contributor is going through them (issue #3013). No claim of a first decipherment is made.

## Remaining gaps
- the end of *prio[re]* (c. 597v) - blocker: needs-physical-access; the word runs into the binding, and the image is the largest the archive offers. *Il … di Roma* fits *priore*

## Escalation
- [x] siblings: 341 c. 21r with its clear copy c. 22r, and 351 c. 201v, give the whole key
- [x] clear-pages: cc. 596 and 598 are other clear letters (catalogue vetting, 6 Nov 2026); no decipherment
- [x] known-keys: the key of 341 c. 21r applies unchanged; the DECODE key tables of 1539-1546 were not compared (see Prior art)
- [x] print: inventory, Desjardins III, Tomokiyo, Lasry, HCPortal register: nothing
- [n/a] key-rebuild: every sign has a value
- [x] retry: the two passages were read again on the image, 22 Dec 2026
