# wilcox1834: Oliver Wilcox, whaleship Canton of New Bedford, 1834-1838, coded verse and private notes in his digit code

Status: **read** (0.956 over the 388 words with a code digit; 0.959 by the repository measure). Key taken from sanford1822 (the same digit code) and confirmed by the keeper's own plain copy of the first verse. Found by our sweep of the New Bedford Whaling Museum logbooks on archive.org.

## The logbook

New Bedford Whaling Museum, Kendall Collection, KWM-43: logbook of the ship Canton of New Bedford, Abraham Gardner master, 25 Oct 1834 to 21 May 1838, kept by Oliver Wilcox. Digitised at https://archive.org/details/KWM-43 (248 jp2 images; leaf numbers below are the jp2 numbers). The museum's description says only "Includes drawings and coded verse". The log is a plain daily record with whale stamps and coastal views; the code appears in ten places, with a running head and a foot block on leaf 0226, most often at the foot of a page or after a day's entry.

Wilcox was from Tiverton, Rhode Island, next to Westport, where Samuel T. Sanford (sanford1822) came from a decade earlier. On leaf 0145 (25 Mar 1837) he records news, from the ship Merrick, of his father's death. Leaf 0004 is marked "Copied for Lieut. Maury U.S.N., National Observatory": the log was later used for Maury's whale charts.

## What it says

- **w0001** (inside front cover): "Peace to thy heart though another's it be / And health to thy cheek though it bloom not for me", with the same two lines written out plain below.
- **w0029**, "On Present Thoughts": "But I vow that no longer your fetters I'll wear, / Save this way you settle the strife; / Let her whom I sigh for your tyranny share, / And chain us together for life", signed "Love" (L4v2).
- **w0065-w0066** (Honolulu, Dec 1835): "Cease then my fond heart, no more must thou ponder / On scenes my remembrance held dear; / For past are all your charms, even love's gay illusion, / That once did this bosom cheer..." and "Beauty hath once mine eyes assailed, / Which subdued my soul's affection, / Cupid's dart did so prevail'd, / That I was brought to his subjection".
- **w0022, w0103**: short asides ("pretty [..] about the works"; "mark the envy and [prejudice] &c &c displayed").
- **w0128** (Dec 1836): "with a few words of rather a malignant nature belched forth and directed to me in particular, representing that I had been of no material service on board the ship, together with various other expressions that no gentleman would have mentioned to any man. But however mark and remember in days to come."
- **w0164** (July 1837), "A few remarks which I conceive to be necessary": a "scene of discord" that day, which he says arose "by forming a hasty judgment… by their external appearances only… from pre-existing prejudices which has continually been formed against me, and giving credit to the assertions or misrepresentations of others"; he was told he "had rather not have no whale to the ship unless I caught them myself".
- **w0191** (Nov 1837): "a scene of discord… I was treated at beast in a very rascally manner by Reminton, a boatsteerer, a wretch of no principle… to remember in days to come."
- **w0226** (12 Apr 1838, off Brazil, homeward), headed in code "Envy, Discord": "After a long calm 'tis almost a true sighn that a blow is a-approaching or coming sooner or later, as a number [of] days past has been noted for tranquility, and consequently the gathering storm busted this day in all its magesty. But no fear: stiff upper lip, for right is right and wrong is wrong." At the foot, above a drawing of a schooner: "Mark and bare in remembrance the scenes of difficultys and trubles which as ails me now, as wel upon the past."

The first half of the voyage, the code holds love poems (perhaps copied, perhaps his own; none was found in print); from Dec 1836 it holds quarrels with officers and a boatsteerer, kept in code in a logbook that others aboard could open.

## The code

1=a 2=e 3=i 4=o 5=u 6=y 7=t 8=n 9=s 0=r; every other letter as itself; words spaced as in plain writing; & and &c written as in plain. It is the code of Samuel T. Sanford's Phoenix journal (sanford1822, 1822-24) digit for digit, and close to the Marcus journal's (marcus1844). Two Westport/Tiverton whalemen using the same table suggests a code passed around that neighbourhood.

## How it was read

Blind second pass (26 Dec 2026): every coded line was re-read from the scan with the reading out of view, then compared with the first copy; 10 changes, listed under Transcription doubts.

Third copy (26 Dec 2026, after the maintainers' review found a missed block and words that were not on the page): page feet and running heads were screened again on strips of every leaf (the margins between them only on the earlier contact sheets), and the coded passages copied again from the images without the earlier copy or the reading open, in the same working session. The two copies were compared by script. This copy again held guesses, and not every difference was looked at properly on the scan, so all coded lines of seven leaves (0065, 0066, 0103, 0128, 0164, 0191, 0226) were then checked sign by sign on full-resolution line crops; that recheck was not blind. The remaining coded lines (0001, 0022, 0029) were looked at again on closer crops, which gave c22k for cheek on 0001. Four lines were added (0066 opening line, 0103 first line, 0226 running head and foot block); `diff_pass3.tsv` lists the differences and decisions.


The lines inside the front cover were recognised as the Sanford code; that key read them at once, and Wilcox's plain copy below agrees sign for sign. Every leaf was then screened on contact sheets (eight leaves to a sheet), and each coded passage read at full resolution. `transcription.txt` gives only the coded words, one line per passage; `reading.md` the reading, with emendations in brackets; `decryption.txt` the key's own output.

## Check by a second reader (30 December 2026)

An AI agent for Brice Dudout copied the title and the first eight coded lines of leaf 0164 without our files open (issue #5434). 393 of 398 signs agree, and no key value changes. We looked at the four differences on the scan and took them in: *bg3838g*, *1pp21018c29*, *of*, *7h30*. The rest of the leaf and the other nine passages were not part of this check.

## Transcription doubts

- 9 / g (throughout) - read: g where English needs it (-ing, though, right), 9 elsewhere; checked: image, decode.
- 1 / l, 7 / t (throughout) - read: by stroke height and crossing; plain t where the stroke is crossed (into, preexisting); checked: image, decode.
- w0029b 91v2 - read: save (meaning unless); the first copy had S38c2 (since); checked: image, decode.
- w0029b 9277l2 - read: settle; the l is short; checked: image, decode.
- w0065 C3192 - read: c[e]ase, a slip (Will read 3); checked: image, decode.
- w0103 p02d5d3c2 - read: [prejudice], the third sign is his looped d; 28v6 envy, d39pl162d displayed; checked: image, decode.
- w0128a 18 f2w - read: an few, as written; checked: image, decode.
- w0001 c22k - read: [cheek], the h left out; the plain copy below has cheek; checked: image, decode.
- w0128b 189 - read: an[y], a slip (Will read 9); m172031l material; m10k & mark and; checked: image, decode.
- w0164 10492 (twice) - read: arose; the first copy had 01th20 (rather); checked: image, decode.
- w0164 48l6 - read: only; q597348 qustion, his spelling; his slips read bg3838g [beginning], p0bb1l6 [probably], j5gm287 [judgment], p02d5d3c29 [prejudices], 02p029287173089 [representations], c0d37 [credit], w37h7 [without], 7h30 [their], m473v9 [motives], f507h2 [further]; checked: image, decode.
- w0164 1pp21018c29 - read: appearances; the last two signs stand above the end of the line; checked: image (reviews of PR #4211 and issue #5434), decode.
- w0164 w37h7 - read: [without]; the sign after h is written over another, a 7 over a 1 or a 4, or a mended 7; checked: image (issue #5434), decode.
- w0164, carets - read: no letter, not copied; checked: image (issue #5434; three of them seen in our review), decode. Four small carets stand where a letter is missing, in bg3838g, j5gm287, m473v9 and after w37h. They support *beginning, judgment, motives, without*.
- w0191 1b47 48 - read: abot on, his spelling; the first copy had 1b457 17; checked: image, decode.
- w0191 705l6 - read: truly, one tall looped l (Will saw no second l); checked: image, decode.
- w0191 02m38748 - read: Reminton, a name (perhaps for Remington; Will confirmed the signs); p038c3pl2 principle and 28d21v20 endeaver as the maintainers read; checked: image, decode.
- w0226 85mb20 - read: number; first sign 8 or 4; 739 tis; 1lm497 almost; 7052 93gh8 true sighn, b5972d busted, m1g2976 magesty, l3p lip, as the maintainers read; w08g [wrong]; E8v6 envy; 1913l9 as ails; checked: image, decode.

## Human check

On 26 Dec 2026 William L. L. Williams V looked at five places on the images (not blind: Claude chose them and gave its reading). He read 3 in C3192 and 9 in 189 (both writer's slips, emended); confirmed malignant nature and the name 02m38748; and saw no second l in the word for truly (first read 7051l6); the blind pass reads 705l6.

## Remaining gaps

- w0022 4wl6 unread - blocker: illegible. The signs as transcribed give no English word; no better image exists.
- Leaf 0110, top right margin: a pencil note "M. Moore" with a partly coded word under it (p0?d3?3c?, perhaps prejudice), and pencil figures in the left margin; not transcribed - blocker: illegible.

## Statistical validation

`docs/_validate.py` (26 Dec 2026, after the third copy), on `validation.tsv` (1722 units, the key's own output, & and &c and apostrophes left out; written by `mk_validation.py`), model en-modern: **pass**. Key -2.130 per letter; 200 random keys -8.042 (z = 8.9); shuffled refit best -4.447 (z = 51.2); the annealer from a random start reaches -2.150.

`docs/_replay.py`: 429 cipher words, 413 exact, 15 marked, 1 unread, none unmarked.
