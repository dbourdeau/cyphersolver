# Bensberg cipher postcard to Emmy Kr[…], 3 January 1908 (catalogue 5310)

Status: read in part

Class since 1 Jan 2027: **read (at least 75% of the cipher words)**, by the thresholds of README Conventions; the counts are unchanged. Lines that cite the 95% bar are older.

The writer thanks Mieze for a New Year’s Eve card, mentions counter duty until noon and a letter in a Dresden–Zittau bundle, and signs Schmatz Matz. The address appears to give Leutersdorf near Zittau. The writer’s occupation remains unknown. The strict count is 84 of 97 cipher words, with 13 holes.

**Partial published key extended from the ciphertext.** [JOPPA5 (Tomáš Pavuk)](https://github.com/JOPPA5/hcsolve/blob/48e850e25723f701fed87fd7fec1f8c95861aee6/ciphers/hcp-919/NOTES.md) identified the alphabet, read much of lines 1–3 and recognized isolated words including IMMER and DER BRIEF. The extension gives a continuous reading of lines 4–22. The profile uses “read with known key” with the contribution “key extended or corrected” because the starting table was published for this card.

A long stroke with a foot point supplies **u** in HEUTE and TUN. An upright T gives **w** in WEIL and WERDEN, a plain cross **o** in VOM and SO, and two slants **v** in VIEL and VON. The crossed oval as **[ö]** rests on BÖSE alone. KARTE and DANK support the earlier tentative k and a. The fork-shaped g in GUT also occurs in GRÜSSE. Interchanging v and w would give SILWESTER, VERDEN, VOHL and WON.

At R14–15 the first group after AUF gives GE?OMMEN. Its third sign has an open curve like the final n of the same group. I read GENOMMEN, hence *aufgenommen*, with the n still marked. GEKOMMEN also fits the length. The preceding *ich hatte ihn* favors *aufgenommen*.

[Cipher side](https://api.hcportal.eu/media/2818/cpc_1908-01-03_DE_Bensberg_DE_Oberlausitz__adr.jpg) and [other side](https://api.hcportal.eu/media/2817/cpc_1908-01-03_DE_Bensberg_DE_Oberlausitz__pic.jpg) from the Tobias Schrödel collection, Historical Cryptology Portal. The photographs are linked. Republication rights were not verified.

## How to check the text

The [transcription](transcription.tsv), [key](key.tsv) and [literal decryption](decryption.txt) follow the same row order as the [German reading](reading.md). The [English translation](translation.md) retains the gaps. The complete message is in cipher. Printed captions and postal addressing are outside the count. Brackets mark uncertain or supplied text. Each bracketed word or […] counts as one hole. Punctuation, case and word division are editorial.

R1–22 run down the left panel. Each character is a sign label except for the possible punctuation marks ¿ and comma. The superscript pair X belongs to the preceding low point. The unassigned labels k (a curve, distinct from the twice-crossed stem for k) and .X yield question marks. The key lists shapes, sources and the rows used for each assignment. The three paragraphs group R1–12, 13–19 and 20–22. The reading joins words broken across rows. At R5 the final s of MITTAGS starts SCHALTER. At R6 the m of MSOLL completes WRU M. The reading keeps GESCHMEKT as written.

Run `python replay.py` in this folder to check the literal output, validation pairs and word count. From the repository root run `python docs/_replay.py bensberg1908 --check` and `python docs/_validate.py bensberg1908`. The latter tests the full proposed transcription, including doubtful assignments. It measures language fit on the same text.

## Transcription doubts

- R1–4 curls, slants and cross - read: g, o in VOM and [v] in SILVESTER; checked: image, decode, transcription; JOPPA5 supplies both curled g forms. The cross at the rule resembles the other o signs. A smear weakens the two slants in R4.
- R6–8 after the crossed stem - read: Muk[l?], w[a]rum, [denn?], b[ö]se and Muk[o?]; checked: image, decode; the two endings differ. WRU M may lack a low point for a. The copy gives DEIN where the sense suggests DENN. The oval with a bar occurs once.
- R9 and R11–12 - read: IST? and Silvesterabend[s]; checked: image, decode; the hook and point resemble punctuation. The isolated s could belong to the preceding group.
- R13–15 - read: [ein?] Bund Dresden Zittau aufge[n]ommen; checked: image, decode; the literal EICH ends with an open curve. The next row starts with crowded strokes. The open third sign of GE?OMMEN resembles n.
- R16–18 - read: geschmek[t], IMMER and S[U]CHT; checked: image, decode, transcription; the final t rests partly on the word. Three-piece t and two-piece d differ only in their dots. The mark before ICH looks like a fleck. JOPPA5 also recognized IMMER. The slant for u in SUCHT is nearly continuous like b.
- R19–22 - read: n[ä]chstes, LEB, HERZINNIGE, GRÜSSE and Mat[z]; checked: image, decode; the two superscript marks over the low point are unique. Compare the arm of l in LIEB and the fork of g in GUT. The panel rule obscures the last caret.

## Remaining gaps

- R4, R6–8 and R16–22 - blocker: illegible. Faint dots and short arms blur the distinctions between t and d and between u and b. The slants, pet names and last caret need a clearer view of the pencil marks.
- R7 and R19 - blocker: too-short. The crossed oval and the point with two upper marks occur once each. Neither umlaut can be checked on a second occurrence.
- R6–7 and R11–15 - blocker: needs-physical-access. WRU M, DEIN, the detached s, EICH and GE?OMMEN have no parallel copy. A better view could distinguish a lost dot from a missing letter and open n from ch.

## Escalation

- [x] siblings - No matching second card or parallel letter emerged from the Bensberg and recipient searches.
- [n/a] clear-pages - The postal address helps locate Leutersdorf. The other face has a printed cartoon. Neither repeats the message.
- [x] known-keys - Applied the secure and tentative readings in JOPPA5’s entry for HCP 919. The portal record lists no separate key.
- [x] print - See PRIOR_ART.md for the searches by place, recipient and signature.
- [x] key-rebuild - Compared the extra values from lines 1–14 with the remaining lines. Swapping v and w spoils several words. The lower rows were visible during copying.
- [x] retry - Compared the two open loops in R15 and revisited the crowded slants against the full scan. The marked signs remain doubtful.

## AI disclosure

OpenAI GPT-6.3 Astra transcribed the signs after seeing JOPPA5’s partial reading and inferred the additional values. Anthropic Claude Opus 5.5 saw the proposal before checking the image and reapplying the key. Its comparison of the open curves in row 15 favors genommen. OpenAI Codex prepared the files and checked the readings against the scans. No person collated the signs for this submission. See [earlier readings and search limits](PRIOR_ART.md).
