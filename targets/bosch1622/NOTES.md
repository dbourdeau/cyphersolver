# bosch1622: a letter of 26 June / 6 July 1622 with "Bosch." at its foot (BSB Clm 10421, scans 89-90)

Status: decoded, not read. **Counted with sure words only and every code as a hole, 6 of 55 cipher items are read (10.9%).** With probable words added it is 22 of 55 (40.0%); with the codes left out as well, 22 of 53 spelled words (41.5%). The two denominators differ by the two numbers glosses elsewhere give as names (82 and 35): 53 spelled words + 2 codes = 55. No human has read the manuscript.

Prepared with Claude agents, for Brice Dudout (22 Dec 2026). The working files are in French; this page is the English account.

## The document

Munich, Bayerische Staatsbibliothek, Clm 10421 (Collectio Camerariana), digitised microfilm [bsb00116469, scans 89-90](https://www.digitale-sammlungen.de/en/view/bsb00116469?page=89), marked f. 44, Public Domain Mark 1.0. No image is in this folder. The BSB describes the volume as letters of Rusdorf, vol. III, 1620-1626, mostly autograph drafts, the rest copies.

- **Text**: German mixed with Latin, in clear, with number cipher inside sentences and sometimes inside words.
- **Date on the leaf**: "den 6 Julii / 26 Juin 1622", after a sign (tt) that stands where a place would.
- **Writer: not named on the leaf.** The volume makes Johann Joachim von Rusdorf probable.
- **"Bosch."** is written twice at the foot, with no closing formula. It can be a signature or a note of the addressee. **Bosch as recipient is a hypothesis**, for these reasons: the volume holds letters by Rusdorf; a letter of the same date in it (scans 73-74) has "Al cancelliere de Heidelberg" in the same place and tells the same events; scan 75 sends letters through "nostro buon sig.re" *bosch* (spelled in cipher), who forwards them; and scan 90 asks that enclosed letters be passed on to "communem nostrum am[icum]". Rusdorf later obtained a royal safe-conduct for "le Docteur Bosch à Nürnberg", employed in Germany (July 1623; Cuhn, *Mémoires et négociations secrètes de Mr. de Rusdorf*, vol. I, 1789, p. 106, [scan 120](https://www.digitale-sammlungen.de/de/view/bsb10717032?page=120)). That he is the same man is likely, not shown.

## The cipher

Numbers up to about 30 stand for single letters, in short alphabetical runs (6-8 = a b c, 12-17 = p q r x y z, 22-25 = l m n o, 26-28 = s t u); some larger numbers stand for names and titles. `key.tsv` holds 22 letters and 10 names. All come from the interlinear glosses of the time on another letter of the volume, in French, scans 111-112.

This is **not** the cipher of `rusdorf1622` (scans 73-77 of the same volume, pull request #3066), whose key comes from scans 497-503: there 13, 19 and 22 are all *e* and 10 is *b*; here 13 is *q*, 22 is *l* and 10 is *i*. Neither key was used for the other. No key file of this repository was found to match either (a simple script over the key files; best agreement 4 of 10 shared numbers).

## Order of the work (all 22 Dec 2026)

1. **Glosses** of scans 111-112 transcribed by an agent; protocol hashed first (`H-bosch/PREREG-H.md`). The operator had already seen an older transcription of them, so key and measure were made by script.
2. **Test of the key** on glossed words kept aside (13 groups, chosen by an agent that saw only their numbers and places): **79 of 89 covered letters right (0.888)**; 2,000 shuffled keys give 0.117 on average, 0.483 at best; 0.80 was required. This is a test of the key on scans 111-112. It is **not** a share of this letter read.
3. **Key frozen** with all the glosses, before scans 89-90 were opened.
4. **Two blind transcriptions** of scans 89-90 without a key: same number at 245 of 276 positions (88.8%).
5. **Language test**, applied once: the decoded letters score above all 5,000 shuffled keys, z = 5.40 for German and 5.33 for Latin; 4 was required. That bar was set beforehand but is lower than the 5 used for `rusdorf1622`, because this letter is shorter.
6. **Two text readers** (AI agents, different models) worked separately from the key output alone, without the clear text, shelfmark, date or language. A word is *sure* when both give it, both transcriptions agree and every letter is in the key; *probable* when both give it but one of these fails; otherwise *open*.
7. **Extension of the key: could not be measured, so not applied** (`H-bosch/PREREG-I.md`, `RESULTAT-I.md`). Two values later found in glosses are kept apart as key v2. See below.

| scan | sure | probable | open | codes | strict, sure only | strict, sure + probable | codes left out |
|---|---|---|---|---|---|---|---|
| 89 | 5 | 13 | 22 | 1 | 5/41 | 18/41 | 18/40 |
| 90 | 1 | 3 | 9 | 1 | 1/14 | 4/14 | 4/13 |
| both | 6 | 16 | 31 | 2 | **6/55 = 10.9%** | 22/55 = 40.0% | 22/53 = 41.5% |

By letter positions: 104 sure, 30 probable, 140 open of 274. The sure words are *bis, sed, lantag, eilen, in, rgis* (*eilen* is in doubt, see key v2). The hashes were made on one machine, with no outside timestamp.

## Two values with glosses: key v2, kept apart

Glosses of the time found after the key was frozen settle two numbers. They are in `key-v2.tsv`; the frozen key (`key.tsv`, `H-bosch/cle-111-112.json`) is unchanged, and **79 of 89 is the score of the frozen key, not of v2**. An AI agent checked each source below on the image.

| number | v2 | frozen key | glosses |
|---|---|---|---|
| 9 | h | no value | scan 114, three times: 9.6.22.27.19.24 "halten"; 9.6.7.19[..] "habent"; 10.8.9.27.19.24.26 inside "Lichtenstein" |
| 20 | f | e | scan 122: 20.14.6.24.11.19.24.18.6.22 "la ville de Frankendal"; scan 114: 20.10[..]19.23 "fine[m]"; also 18.10.20.20[..] "diferendo" on scan 112. The *e* rests on one struck-out gloss (scan 112) |

On scan 114 a second *f* ("uf zu halten") stands over a number written over another (10 or 20); it is not used.

**The count stays 6 of 55.** The rule hashed before the two text readers worked does not admit another key: `H-bosch/ADDENDUM-H1.md` keeps the frozen key and holds any letter that departs from it at *probable* at best, and `PREREG-I.md` leaves the count at 6/55 when the wider key is not validated. The readers also saw only the output of the frozen key. `decryption.txt` prints the v2 output beside the frozen one, uncounted.

**One of the six sure words is in doubt under v2.** *eilen* (scan 89, 20.10.22.19.24) needs 20 = e; v2 gives *filen*. It stays in the count because the rule fixed it, and a reader who prefers v2 should take it out (5 of 55). In the other direction v2 suits *iagerndorf* (one reader had already corrected the key there), *infr..* and *diff..*. In 29.50.20 (scan 90, before "heimlich") v2 does not give an obvious word. So 20 = f is well supported, not proved for every place.

## Nine other values proposed, in neither key

Nine numbers come back in scans 89-90 without a letter gloss anywhere we looked. From the context, and in part from the two readers: 30 = a, 34 = n, 40 = e, 44 = l, 50 = i, 55 = r, 59 = s, 60 = o, 70 = u.

- **For**: 30, 40, 50, 60, 70 would be a, e, i, o, u, the vowels in order on the round tens. This is an observation made afterwards, not a test.
- **Against, or at least a caution**: on scan 114 two of them stand for persons. "Le 71 et 30" is glossed with two names, the second "le vieil Prince d'Anhalt", and "monsieur 50 et 110" send their greetings.

They could not be tested. The bar was fixed first each time: at least 10 positions and 5 of the numbers under test (these nine and 20 = f).

- **Scans 121-122** (French, August 1624, glossed): one position, 20 in "Frankendal" (`H-bosch/PREREG-I.md`, `RESULTAT-I.md`).
- **Scans 113-114** (f. 56, French draft, glossed, same cipher), of the **same date as this letter, 26 June / 6 July 1622**, and telling the same events. The numbers under test are almost absent: 20 and 30 once each in the one transcription made, a few more at most on the image, and 30 and 50 there are persons. Fewer than 10 positions and fewer than 5 numbers, so the early stop written in the protocol applied: no second transcription, no score. The protocol was hashed before the transcription (SHA-256 fc531f73..., file not included here).

**The rest of the volume** was gone through once for other passages in this cipher, on reduced images: 24 scans at 640 px wide, 40 at 480 px, the other written pages at 330 px, and 114 pages that a script sorted as nearly blank at 190 px. For everything under 400 px, which is most of the volume: **thumbnails only, not conclusive**. A short group of numbers can be missed at that size. Nothing else in this cipher was recognised, apart from one unglossed run on scan 93 (German, September 1624) whose cipher is not determined. Runs with many numbers above 30 (scans 242, 308, 335, 507) were taken for other ciphers by their look, without a test.

With these values several passages would become plain (for example *itineris*, *incredibile*, *Jägerndorff*, *neutralisten*, *in campo*), which is a lead for the next worker and is not counted here.

## What can be said

Nothing here is a continuous reading. In clear, the writer has been to Ödenburg (Sopron), "ubi celebratur dieta ungarica"; reports the defeat of Duke Christian, brought by "francisco magno", who was knighted for it; the envoys of Bethlen Gábor leaving the diet; the grievances of the Hungarians, nearly all granted; the coming coronation of the empress; the diet called to Regensburg for 1 September; the preparations for the siege of Glatz; and Father Hyacinth sent to win the king's consent to moving the electoral dignity to the duke of Bavaria.

## Prior work

**No earlier publication found.**

Searched (by OCR, so a miss does not prove absence), for June-July 1622 and for words of the clear text:
- Rusdorf, *Consilia et negotia politica*, ed. Loen, 1725 ([bsb11056958](https://www.digitale-sammlungen.de/de/view/bsb11056958));
- Cuhn, *Mémoires et négociations secrètes de Mr. de Rusdorf*, 1789, vol. I ([bsb10717032](https://www.digitale-sammlungen.de/de/view/bsb10717032)) and vol. II ([bsb10717033](https://www.digitale-sammlungen.de/de/view/bsb10717033)).

The pamphlet *Nachtrab Anhaltischer Cantzley*, 1624 ([bsb10514675](https://www.digitale-sammlungen.de/de/view/bsb10514675?page=33)), examined for `rusdorf1622`, prints two Rusdorf letters of September 1621, not this one.

DECODE, by keyword (10421, Clm, Bosch, Rusdorf, Streiff, Camerarius): only the Rusdorff-Oxenstierna letters of 1628 (R4333-R4337) and an unrelated Riksarkivet key record (R4126). Cryptiana (`unsolved.htm`, `GL.htm`): only the 1628 letters. `catalogue.json`, `research/leads.json` and the targets here: no entry for this letter; Clm 10421 is only named in passing in the vetting of lead 3980 (Clm 10420).

Not opened: VD17; Tübingen Fo XII a 413; Halle; the 1727 issue of Loen.

## Transcription doubts

- 31 of 276 positions where the two transcriptions differ - read: `?` in `decryption.txt`; checked: image, two blind transcriptions, no third reading
- 82 inside a word on scan 89 (26 82 12 40 55) - read: 82; checked: both transcriptions agree. As a title it does not fit there, and a slip for 28 = u is possible
- right edge of scan 90, where line ends are lost in the binding - read: `[..]` in the transcriptions; checked: image

## Remaining gaps

- the nine proposed values above - blocker: workable. A glossed passage in the same cipher that contains them would settle them; scans 113-114 and 121-122 do not.
- 31 open and 16 probable spelled words - blocker: workable. Most wait on those values.
- 2 codes (82, 35), whose glosses from scans 111-112 do not clearly fit here - blocker: open-codes.
- line ends lost in the binding on scan 90 - blocker: illegible.
- no human reader - blocker: not-attempted.

## Files

| file | content |
|---|---|
| `key.tsv`, `decryption.txt`, `counts.tsv` | frozen key, unedited key output, counts; rebuilt by `tools/export.py` (`--check` compares) |
| `key-v2.tsv` | the frozen key with 9 = h and 20 = f, each with its glosses; not used for any count |
| `H-bosch/releve-gloses.tsv`, `cle.py`, `cle-111-112.json`, `resultat-ecart.json` | glosses, key script, frozen key, test on the words kept aside |
| `H-bosch/transcription-A.txt`, `transcription-B.txt` | the two transcriptions, with the clear text |
| `H-bosch/langue.py`, `resultat-langue.json` | language test |
| `H-bosch/L1.txt`, `L2.txt`, `regle.py`, `lecture-regle.tsv`, `resultat-regle.json` | the two text readers and the count |
| `H-bosch/PREREG-H.md`, `ADDENDUM-H1.md`, `PREREG-I.md`, `RESULTAT-I.md`, `LECTURE-H.md` | protocols and results, in French |

The scripts are kept as hashed. `langue.py` still carries a folder path of the machine it ran on and needs language corpora that are not included; `corpus-de-pg55171.txt` (Project Gutenberg 55171) is listed in the hash files and is not included either. `SHA256SUMS-images.txt` gives the hashes of the scans used.

## Credits

- The glosses of scans 111-112 are the work of an unknown hand of the time; the key comes from them. Key v2 adds glosses of scans 114 and 122.
