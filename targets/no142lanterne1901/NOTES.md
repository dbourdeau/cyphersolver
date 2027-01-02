# no142lanterne1901: 142. in Le Journal, La Lanterne and Le Supplément, 14 February 1901 to 11 December 1902

Status: **read**
Key state: recovered

Same key, added 2 January 2027: [`supplement1902affine/`](supplement1902affine/NOTES.md), three notices headed 1327, 1330 and 139 in *Le Supplément* (the literary supplement of *La Lanterne*), copied and read by João Costa (joaocpst-code), pull request #6091. One key, one entry: their files were moved here.

Not in the catalogue. La Lanterne (Paris), BnF JOD-54, and Le Journal (Paris), personal notices. No image is kept here.

- 14 February 1901, Le Journal, 132 reç. let., p. 6, col. 1: [bpt6k7628714b](https://gallica.bnf.fr/ark:/12148/bpt6k7628714b/f6.item); 64 signs; 10 of 11 cipher words read (90.9%, short-text floor): read
- 16 February 1901, Le Journal, 14, A. L., p. 8, col. 5: [bpt6k76287165](https://gallica.bnf.fr/ark:/12148/bpt6k76287165/f8.item); 33 signs; 5 of 6 cipher words read (83.3%, short-text floor): read
- 19 February 1901, La Lanterne, 142., p. 4: [bpt6k7503371n](https://gallica.bnf.fr/ark:/12148/bpt6k7503371n/f4.item); 133 signs; 26 of 28 cipher words read (92.9%, short-text floor): read

- 29 November 1902, Le Supplément, 1327. Pas let., p. 4: [bpt6k75083160](https://gallica.bnf.fr/ark:/12148/bpt6k75083160/f4.item); 96 signs; 22 of 23 cipher words read (95.7%): read
- 2 December 1902, Le Supplément, 1330., p. 4: [bpt6k7508317d](https://gallica.bnf.fr/ark:/12148/bpt6k7508317d/f4.item); 102 signs; 18 of 21 cipher words read (85.7%): read
- 11 December 1902, Le Supplément, 139., p. 4: [bpt6k75083219](https://gallica.bnf.fr/ark:/12148/bpt6k75083219/f4.item); 205 signs; 37 of 41 cipher words read (90.2%): read

Together 118 of 130 cipher words read (90.8%): 41 of 45 in 1901 (91.1%) and 77 of 85 in 1902 (90.6%). Words printed in clear are not counted. Method: key recovered from ciphertext-only.

## Found before

This project's review of 13 December 2026 (`research/audit_2026-12-13_supplement_key`, PR #2206) gives this key for 18 notices of *Le Supplément* of 1902, with a few words read from each in machine text. The three notices of 1902 here are among them. The three of 1901 are not. Bryce Adams found the key separately in the notices of 1901 and read them first; João Costa found it again, from the ciphertext alone, in those of 1902, and made the first full copies and readings of them. The other 15 notices of 1902 are not copied yet.

## The key

The cipher alphabet takes every third letter of the alphabet without W, starting at C: A is C, B is F, C is I, D is L, E is O, and so on.

## Why the key is right

- The whole table follows from one step (3) and one start (C).
- 19 February 1901 was a Tuesday, and the notice speaks of Tuesday.
- The same key gives two notices printed a few days earlier in another paper. The first says that the writer will use "this alphabet" in a "new paper"; the third stands in another paper five days later. All three fit together: Bordeaux is named on 14 and 19 February.

- 11 December 1902 names Tuesday the 16th, Wednesday the 17th and Thursday the 18th; the calendar of December 1902 agrees.

That the writers of 1901 and 1902 are the same is not shown. The alphabet of [`lanterne1902affine`](../lanterne1902affine/NOTES.md) (27 December 1902) is this one started one letter later, from D.

## The headings

The three headings differ: 132 (14 February), 14, A. L. (16 February) and 142. (19 February). Whether 132 is a misprint for 142 is not known. Who printed the notice of 16 February is not known; it may be the other person. 16 February 1901 was a Saturday, the day that the notice names.

## How sure the words are

A word counts as read only when the key gives it exactly. A word with a wrong, missing or extra letter is a hole, also when the meaning is plain; in reading.md it carries square brackets where we put a letter right. Words that the writer cut short are completed by us in round brackets.

## Checked in the review (29 December 2026)

An AI agent compared every sign of the notice of 19 February with the BnF scan and ran the key by script. Differences are listed below. No earlier reading was found. No person has checked the signs or the reading.

On 30 December 2026 the two notices of Le Journal were added from issue #4886. They were run by script and counted; they were not compared with the page images, because the BnF server asked us to stop (error 429).

## Checked for the notices of 1902 (2 January 2027)

The review (AI agent) ran the key by script and counted again: the key gives 80 of 85 words, and by the strict count 77, because *li.* (twice) and *limoge* are counted as holes. The scans were not opened in the review; the contributor's agent compared every letter with them.

## Transcription doubts

- Logtko, cnb (lines 1 and 2) - read: Logtko, cnb; checked: image, decode; faint print, the shapes agree with the words.
- 1902: oqrbp, utq, comlb, jedfog, zb - read: as printed; checked: image (by the contributor's agent, up to 4x), decode; the key gives no French word with them, and *zb* (*zi*) may be a pet name, as in `lanterne1902affine`.

## Remaining gaps

- 14 February 1901: oidbdcd (ecrirar); 16 February 1901: qtmdpocm (nourveau) - blocker: too-short; one wrong and one extra letter in print; each notice was printed once
- 19 February 1901: tm, gmtg - blocker: too-short; a wrong, missing or worn sign; the notice was printed once, so nothing can prove the correction
- 29 November and 2 December 1902: kb. (li.), a pet name or a cut word; 2 December: oqrbp (enfiv for *enfin*), utq (gon for *ton*); 11 December: kbntuo (limoge for *Limoges*), comlb (aeudi for *jeudi*), jedfog (tjrbes for *Tarbes*), zb (zi, perhaps for *si*) - blocker: illegible; wrong or missing letters in notices printed once

## Escalation

- [x] siblings: the project's lists of French newspaper notices and the contributor's sweep were searched for the same heading; what was found is named above. 15 more notices of Le Supplément of 1902 in this key are listed in the review of 13 December 2026 and are not copied yet.
- [n/a] clear-pages: no clear copy is known.
- [x] known-keys: the keys of the French newspaper notices in this repository were compared.
- [x] print: Müller's list covers Le Figaro only; no print is known.
- [x] key-rebuild: the key is a rule.
- [x] retry: the open words were read again on the scan.

## Credit

1901: Bryce Adams, with Antigravity (Gemini): transcription, key, reading and translation (issues #5014 and #4886, CC BY 4.0). Counts, comparison with the scan and files: the review (AI agent).

1902: João Costa (joaocpst-code), with Antigravity: copies from the scans, key found separately, readings, translations and control scripts (pull request #6091; CC BY 4.0 for data and text, MIT for scripts). The key and short readings of these three notices: this project's review of 13 December 2026 (PR #2206).
