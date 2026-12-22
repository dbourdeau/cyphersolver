# paging_bnf: BnF ambassadors' letters, second part (22 Dec 2026)

Continues `../paging_early/`. Route: `openapi.bnf.fr` IIIF v3 by curl-like requests, one image every 2-3 s; contact sheets, then the
suspect pages at full reading size, then the neighbouring leaves for a decipherment.

## Volumes

| Volume | Ark | Views | Result |
| --- | --- | --- | --- |
| fr. 15985 | btv1b10724071x | 123-490 (end) | Spifame de Buisseaux 1611-1612: much cipher, all glossed; held |
| fr. 15988 | btv1b10086094q | all odd views | Deselle, Desmarets, Tillières 1615-1620: glossed; held |
| fr. 15989 | btv1b100860955 | all odd views | Tillières 1621-1624: one key, glossed; held |
| fr. 15955 | btv1b9061220q | all odd views | French envoys glossed (held); **Maurice of Orange to Vosbergen, 13 Dec 1618, ff. 171-172: ready** |
| fr. 15979 | btv1b9061227m | all odd views | Beaumont 1604-1605, drafts and letters: no cipher seen |
| fr. 15957 | btv1b90612926 | every 4th opening from 6 | Du Maurier 1616-1618: glossed; held |
| fr. 15959 | btv1b9061291s | every 4th opening from 6 | Du Maurier 1621-1623: glossed; held |
| fr. 15958 | btv1b9061189c | every 4th opening from 6 | Du Maurier 1619-1620: glossed; held |
| fr. 16151 | btv1b52000533f | every 4th view, 6-698 of 850 | Césy, letters and memoirs: no cipher seen |
| fr. 16150 | btv1b90643163 | every 4th opening from 6 | Césy, Constantinople, minutes and copies: no cipher seen |
| fr. 16153 | btv1b9063795s | every 4th opening from 6 | Césy 1628-1631, minutes: no cipher seen |
| fr. 15972 | btv1b10721410g | every 7th view from 233 (1-232 done by paging_early) | several ciphers, every cipher view opened is glossed; held |
| fr. 16039 | btv1b10027481z | every 7th view from 132 (1-131 done by paging_early) | Villeparisis 1564, cipher deciphered in the margin (held); no cipher seen after it in the sample |
| fr. 16112 | btv1b10722639f | every 4th opening from 6 | Spain 1603-1607: two sign ciphers, glossed; held |
| fr. 16128 | btv1b10721526z | every 4th opening from 6 | Brussels 1606-1608: glossed; held |
| fr. 16129 | btv1b10724080w | every 4th opening from 6 | Brussels 1609-1611: one cipher passage in the sample (view 94), glossed; held |
| fr. 16130 | btv1b107227190 | every 4th opening from 6 | Brussels 1612-1615: glossed; held |
| fr. 16131 | btv1b10722489r | every 4th opening from 6 | Brussels: one cipher letter in the sample (view 442), glossed; held |
| fr. 16118 | btv1b107220232 | every 4th opening from 6 | Spain, 1620s: one sign-and-number cipher, glossed; held |
| fr. 15934 | btv1b9007198j | every 4th opening from 6 | Rorté 1633-1645: long unglossed passages of 1635 read with the key of the glossed ones; held |
| fr. 16085 | btv1b9060902w | every 4th opening from 6 | Venice, cover names (Julien, Marin, Melon): glossed; held |
| fr. 16082 | btv1b90609039 | every 4th opening from 6 | Venice: glossed; held |
| fr. 16106 | btv1b90096628 | every 4th opening from 6 | Vivonne de Saint-Gouard, Spain 1574, 1578-1579: many pages of unglossed cipher, but both keys are printed by Tomokiyo; held |
| fr. 16108 | btv1b9009660f | every 4th opening from 6 | Vivonne 1581-1582: many pages of unglossed cipher in his second (Longlée) cipher, key printed by Tomokiyo; held |
| fr. 16113 | btv1b10722673d | every 4th opening from 6 | Spain 1607-1609: cipher glossed; held |
| fr. 15920 | btv1b9061940w | every 4th opening from 6 | Germany 1606-1607: Landgrave Maurice of Hesse and others, glossed; held |
| fr. 16116 | btv1b107222282 | every 7th view from 6 | Spain 1614-1616: at least three sign ciphers, glossed; held |

27 volumes, after a second reading of the five paging_early records (fr. 15994 and 15995).

## What the sampling can and cannot say

Only fr. 15985 (to the end), 15988, 15989, 15955 and 15979 were paged systematically, the last four on odd views. The other 22 were sampled at
the step in the table, because one correspondence in one cipher is one entry and a gloss anywhere gives the key. Sampled pages were
scored by a small image classifier trained on this lane's own pages, and its suspect pages were looked at by eye; thin or mixed cipher lines
can score low and be missed. So "no cipher seen" and "glossed" hold for the views opened, not for the volume. A short single letter in another
cipher, like the Maurice of Orange letter, can still lie between the sampled views.

## Finds

One ready record (Maurice of Orange to Vosbergen, 1618), 15 held entries. The French Court's own copies are almost all deciphered between the
lines on receipt. The unglossed pages are of two kinds: letters received by the ambassador himself (Rorté, fr. 15934), and volumes whose
decipherments were written on separate sheets (Vivonne, fr. 16106, 16108). Both read with keys already held or drawn from neighbours. No full
decipherment was made here, except the test phrases named in `held.json`. The filed separate decipherments of Vivonne were not matched letter by letter.

## Blocks

None: no 403, 429 or bot check. Two views of fr. 16153 (594, 598) are past the end of the volume (404).

## What is left

- fr. 15987 (btv1b9060910f): even views near the cipher.
- fr. 16151 (btv1b52000533f): views 699-850.
- The unsampled views of the 22 sampled volumes.
- Volumes queued but not opened: fr. 16117 (btv1b10724102v), 16115 (btv1b107215905), 16114 (btv1b107232129), 16125 (btv1b10723120f).
- Never queued: fr. 15870-15889, 15918, 15919, 15921, 15922, 15933, 15948-15951, 15953, 15967, 15971, 15973, 15974, 15980, 16040-16045,
  16080, 16081, 16084, 16093, 16103, 16109, 16111, 16123, 16124, 16126; Cinq cents de Colbert, Dupuy, Baluze, Clairambault, Italien, Espagnol.
- Better odds than more letters to the Court: papers kept by the ambassador (letters he received) and intercepted foreign letters.
- fr. 3029 and 3092 are withheld and were not touched.

## Second reading by lane paging_bnf2 (22 Dec 2026)

The one ready record of this lane was read at the second reading and moved to `held.json`; `ready.json` is now empty. The work is in `readings/`.
