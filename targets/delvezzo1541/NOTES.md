# Gerolamo del Vezzo to Niccolò Campana, Piacenza, 4 February 1541 (ASF, Mediceo del Principato 349, c. 42r; part of catalogue 2337)

Status: in progress (9 of 17 cipher words read, 52.9%; gaps still workable). No page yet.

Contributed by Yassin En Naimi (GitHub yakinopilsindaco), issue #3013, 21 Dec 2026: transcription, key, reading and translation, with AI
agents (Gemini, Claude, Codex). Checked on the image here on 22 Dec 2026.

Licence: the transcription, key, reading and translation are Yassin En Naimi's, released under CC BY 4.0 in issue #3013. The archive's images are not covered: none is in this repository or on the site.

## Document

Archivio di Stato di Firenze (ASF), Mediceo del Principato (MdP) 349, c. 42r (image 349/0096_C_042_R): a clear letter with 19 groups of figures, 84
figures in all. No decipherment on the leaf.

One catalogue entry, three ciphers. Issue #3013 covers four letters in three keys, so by the rule "one key, one entry" they are three folders: `delvezzo1539` (L1 and L4), `campana1540` (L2) and `delvezzo1541` (L3). The figure cipher here has nothing in common with del Vezzo's cipher of 1539-1540.

## Key

`key.tsv`, two sources:

- **MdP 358 c. 319r**, del Vezzo to Campana, 28 September 1542, with the decipherment of the time between the lines: 27 values. They give 75 of the 84 figures.
- **DECODE R6020** (ASFi_SIVol3_25), a key table in the ASF volume of Cosimo I's keys, 1536-1573: it has the same values and adds four, 11 = u, 15 = a, 16 = g, 24 = e. These four are marked "R6020 only" in the key file. The contributor saw the table by permission of the DECODE team. The maintainers have not seen it.

**No image of R6020 is held here, and none may be published, described as available or sent on.** By the contributor's account, the DECODE team said that its images are for research only.
Literature to cite with it: Megyesi, Blomqvist and Pettersson, "The DECODE Database" (HistoCrypt 2019); Héder and Megyesi, "The DECODE Database of Historical Ciphers and Keys: Version 2" (HistoCrypt 2022).

13 and 19 occur once each and stand in neither source; the contributor suggests u and v. They have no value in the key file.

## Count

Unit: one Italian word in cipher. 9 of 17: *la, Mirandola, re, costì, il, modelo, dela, di, Sine*. Without the values from R6020 alone it is 8 of 17,
because *dela* is written with 15. Eight holes: *[adunatione]* (13), *[frumento]* (30 = l stands for o), *[del te…]*, *[a…]* (last figure blotted), *[avisa]* (19),
*[fanno]* (written *fani*), *[fortezza]* (e left out), *[Monsignor]* (s left out).

## Check on the image (22 Dec 2026)

An AI agent read all the figures from the image first and compared them with the contributor's text afterwards: all 84 agree. The last figure of w07 is a blotted oval with a tail, as the contributor says.
The values of 358 c. 319r were seen (26 ticked off; the key has 27) in place under their glosses.

The contributor's shuffle test was rerun in the review with another Italian word list (89,239 forms): the key gives 12 words, and the best of 1,000 shuffled keys gives 8.

## Transcription doubts

- last figure of w07 - read: not read; checked: image, decode; 0 written over 9, or 9; 30 would give *al re*
- 42 43 (w12) - read: 42 43; checked: image, decode; the 4 has a loop at the left that can look like a 2
- 30 (end of w03) - read: 30; checked: image, decode; the sense wants an o (*frumento*), so probably the writer's slip

The clear text around the cipher is the contributor's; only the cipher signs were compared throughout.

## Prior art

Catalogue vetting of 6 Nov 2026: DECODE, Tomokiyo's Cryptiana, Lasry's list, the printed inventory (Carteggio universale di Cosimo I, vol. I, "Parzialmente in cifra"), Desjardins III and web searches gave no decipherment. On 22 Dec 2026 the HCPortal AI register (local copy) has no entry for these writers or volumes, and one more web search found nothing. DECODE was not searched again. No claim of a first decipherment is made.

## Remaining gaps
- 13 and 19 (w01, w09) - blocker: workable; once each here; other letters in this cipher (1541-1542, filze 349-358) were not searched for them
- w06 *del te…* and w07 *a…* - blocker: workable; no reading proposed holds; another letter in the same key may show the writer's habits
- *frument[o], fan[n][o], fort[e]zza, Mon[s]ignor* - blocker: too-short; letters left out or wrong as written, words fixed by the sense only

## Escalation
- [ ] siblings: 358 c. 319r used; the network's letters of June 1542 (357 cc. 558, 564) are not online
- [x] clear-pages: cc. 12, 41 and 43 are clear letters (catalogue vetting, 6 Nov 2026); no decipherment
- [ ] known-keys: R6020 fits; the contributor is still checking other DECODE keys (R6011-R6027, R6321, R6712)
- [x] print: inventory, Desjardins III, Tomokiyo, Lasry, HCPortal register: nothing
- [n/a] key-rebuild: only two figures lack a value
- [ ] retry: after a second letter in this key is found
