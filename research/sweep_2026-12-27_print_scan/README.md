# Print scan: hidden cipher words in printed catalogues and charter editions sweep (27 Dec 2026)

A search by script, not by eye. Old catalogues and editions print a scribe's cipher letter by letter, and sometimes the editor does not say, or does not see, that it is one.
The script looks for words that make no sense as printed and turn into a known word once a medieval system is undone.

- **Texts:** plain-text layers from archive.org. First pass: 543 volumes, 687 MB (the Catalogue général of French public libraries, Mazzatinti, Coxe, James,
  Bandini, Halm, charter editions, inscriptions, church bells and others), most of them fetched earlier by the other sweeps of 27 December.
  Second pass, 27 December, 05:50: about 830 volumes (text of about 900 fetched, 1.1 GB; Vatican, Riccardiana, Laurentian, Amplonian, Vienna, Milan, Escorial, Arabic
  and Slavonic catalogues, the Notices et extraits, Steinmeyer and Sievers and others). 256 further filtered hits, all noise of the machine text or notes the editors read.
- **Systems tried on every word:** vowel written as the next consonant (b f k p x) or the one before (z d h n t), whole alphabet shifted by 1 to 3 either way, word written backwards.
  A hit needs the result to be a word found in many of the volumes (`scripts/scan.py`, `scripts/f2.py`).
- **Second search:** phrases by which scholars say they could not read something, in Latin, French, Italian, German and English (`scan.py`, `scripts/rem2.py`).
- **Not caught:** dots for vowels, invented signs (print cannot show them), words the machine text garbles, single short words.

## Result

About 8,000 raw hits, 242 after filtering, about 25 real cipher notes. The editors had read nearly all of them, so this source is well worked.

### Read here

**Reims, Bibliothèque municipale, ms. 1269 (J. 748), school verses after f. 12, 13th century.** The catalogue (Catalogue général XXXIX, 1904, p. 367) prints

    qv :: ts :•: rg :.: nt t:rr. v.rn.li t.mp :: re fl :: res trbdfrftpi vpbks xpkstxs dk gnstxr honprfs

and says it "pourrait bien être de la cryptographie". It gives no reading. Two systems follow each other: dots for vowels (one = a, two = e, four = o, five = u), then
each vowel as the next consonant. It is a rhymed couplet in hexameters:

> Quot surgunt terra vernali tempore flores,
> tradere tot vobis Christus dignetur honores.

"As many flowers as rise from the earth in springtime, so many honours may Christ deign to give you."

The printed letters need these corrections: *v.rn.li* and *t.mp* have one dot where two are wanted; *tpi* must be *tpt* (tot); *gnstxr* must be *gnftxr*.
The leaf was not seen for this scan; the French town sweep saw it (`sweep_2026-12-27_french_towns`): *v.rn.li* has one dot there too, *gnftxr* is right on the leaf, and the end of *tpt* is lost in the inner margin. *honprfs* leaves its first o in clear.
**Prior art:** one web search on the verse and one on the shelfmark found no reading. Walther's *Initia* and *Proverbia* were not opened, so it is not claimed as new.
**Written up on 27 Dec 2026:** `targets/reims1269/`. The same couplet stands in ordinary Latin in lines 3 and 4 of the same column.

### Row

Carpentras, ms. 340, notes "en caractères de convention" beside the pope prophecies (`candidates.json`). Not seen.

### Doubtful, no row

- **Reims, mss. 770, 852, 898** (15th c., law and Aristotle copied by the student Christophe Labbé / Christoforus Abbatis): beside his name he signs with a word "en caractères inconnus",
  several times. One word, probably his own name.
- Oxford, Bodl. 100, f. 172v: "a cryptic note or name"; length not given.

### Already known

- Paris, Coislin 126, f. 86: "quelques lignes qui semblent des cryptogrammes" (Devreesse). Read in this project: `targets/coislin126`.
- Cambridge, Peterhouse 75.I, f. 14 and f. 30v (James prints the cipher without a reading): the *Equatorie of the Planetis*, read by Derek Price, 1955.
- Laurenziana, Plut. 20.48, f. 55 (*BRCHK DKBCP NP BNSCXLFP*): in `sweep_2026-12-27_unread_in_print_2`.
- Steinmeyer and Sievers, *Die althochdeutschen Glossen* I, III-V: cipher glosses are resolved by the editors; the remarks on doubtful words were searched, volume II only failed to download.
- Greek catalogues (Lambros, Sakkelion, Gardthausen, Coxe and others): the same scan for the Greek numeral cipher, shifts and reversal found only passages the editors read
  (`../sweep_2026-12-27_greek_catalogues/scripts/scan.py`).

## Access

archive.org, one request at a time. Its full-text search answered mostly with 502 errors, so whole texts were downloaded instead.

Made and checked by Claude Opus 5.6; readings by a model from print.
