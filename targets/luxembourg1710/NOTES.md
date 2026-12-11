# luxembourg1710: the chevalier de Luxembourg, camp before Cambrai, 23 May 1710 (Cambrai, Le LABO, Ms 49): contemporary decipherment aligned, nomenclator rebuilt from it

Status: read in part (Brice Dudout with Claude agents, 3 Dec 2026; 194 of 236 cipher words sure, 0.822; the contemporary decipherment written above the cipher gives the whole text, so the content is existing).

Contributed by Brice Dudout (L'Europe chiffrée), with Claude agents. **The key and the alignment are a proposal of Claude Fable 5.2 (Anthropic), made in one independent API run and not reviewed by a person. The transcription is by a Claude Opus 5.5 agent. The check of the key is not blind**: the whole letter was used to build it. No new text is claimed: the letter was deciphered at the time. What is new is the transcription of the cipher, the alignment of the contemporary decipherment on it, the key as a reusable table, and the places where the cipher departs from that decipherment.

## Source and credit

Cambrai, Le LABO (heritage library), Ms 49: fonds Delloye, liasse 23, piece 49 (stamp "Musée communal de Cambrai, collection E. Delloye"). With thanks to Le LABO and to D. Herbert, who sent scans of the letter on 3 Dec 2026.

**No image is in this repository, and none may be added**: the scans were sent for private use under a form signed with the library. No crop or other derivative is included either. Only the transcription, the key and the reading are published here.

## The document

Two pages. Page 1 is written across the sheet: the heading "Au camp sous Cambray le 23 may 1710", two lines of clear ("J'ay receu la lettre que vous m'avés fait l'honneur de m'écrire, à laquelle je répons par la poste,"), then 19 lines of numbers. Page 2: 8 more lines of numbers with the decipherment above them (C20-C27), a rule, 10 lines of numbers with nothing above them (U1-U10), a clear closing in another hand (probably the writer's) and the signature "Le chevr de Luxembourg".

The writer is Christian-Louis de Montmorency-Luxembourg (1675-1746), the "chevalier de Luxembourg", son of the marshal, then lieutenant general in the army of Flanders, later prince de Tingry and marshal of France (1734). In May 1710 the allied armies of Prince Eugene and Marlborough were besieging Douai; Villars gathered the French army near Cambrai to relieve it. The letter gives the state of things on 23 May: the army has crossed the Scheldt, Villars is reviewing it and means to give battle though he expects the enemy to be entrenched; 156 battalions and 234 squadrons; the allies have attacked the advanced covered way of Douai. Villars did not attack, and Douai surrendered at the end of June. The addressee is not named. "A complete victory that will put you in a position to negotiate with more success" points to a negotiator, perhaps one of Louis XIV's plenipotentiaries at Geertruidenberg (the maréchal d'Huxelles and the abbé de Polignac, March-July 1710). This is a hypothesis.

## The system and the key (`key.tsv`)

Numbers 1 to 493, separated by dots, about one group per syllable or short word: a homophonic syllabic nomenclator with stable values and no superencipherment. Examples: 184 = "M. le maréchal de Villars" (C6 and C20); 42 22 259 = au-x ennemi(s); 52 = de (8 times); 132 = re (8 times); s = 98, 104, 147, 154, 376 or 49; r = 95, 80, 44 or 216; 217 = s/es as a final. 100 of the 101 groups that occur more than once keep one value; the one conflict is 397 (ven in C19, ten in C22). No order of the table is visible in the values (not tested formally). Two numbers in line C13, 156 and 234, are the strengths written in clear among the groups.

427 groups, 198 distinct. `key.tsv` gives a value or a status for all 198: 93 sure (two or more consistent occurrences), 82 single (one occurrence, value = the part of the gloss between two sure groups), 13 uncertain, 7 unresolved, 1 conflict, 2 numbers in clear. `alignment.tsv` gives the value of each of the 427 groups in order.

**How the key was found.** The contemporary decipherment is written above the cipher, but it is not aligned on it. Written in one run, it takes less room than the numbers and runs ahead of them, from 0 up to 10 lines: the text over C5 belongs to the numbers of C8, that over C13 to C19, over C20 to U1, over C26 to U9. It covers all 427 groups; the ten lines U1-U10, which look undeciphered, carry the end of the text written over C20-C27.

- A first attempt (Claude Opus 5.5 agents, 3 Dec 2026) assumed a line-by-line alignment: exhaustive segmentation, EM alignment with and without nulls, an IBM-1 model by line. It found no consistent key, and read nothing in U1-U10. Its two strongest objections (42 22 259 in two unrelated places; "M. le maréchal de Villars" and "M. le mal de Villars" with no group in common) are explained by the drift.
- The key was then proposed by **Claude Fable 5.2 in one API run** (3 Dec 2026), which read the decipherment as one continuous text over the whole cipher: a Gibbs/annealing segmentation anchored on groups whose counts and order match words of the gloss (259 and "ennemi(s)" 5 times each, 443 and "nous" 5 times, 114 and "avec" 4 times, 269 and "plus" 3 times), then group-by-group reconstruction. Without the anchors the segmentation does not separate from shuffled controls. This proposal has not been reviewed by a person.

**Check (not blind).** The full key applied to the whole cipher reproduces the decipherment with a similarity of 0.951, against 0.310 at best (mean 0.199) for 200 shuffled keys. Values taken from C1-C19 only and applied to C20-U10 give 0.720, against 0.324 at best for 200 shuffled keys. Both figures are in-sample: the model saw the whole gloss while building the key, so they are not a validation, and no part of the letter is left for one. A blind test needs another letter in the same cipher (see Escalation).

## Reading and counts (rule #728)

Files: `luxembourg-1710-05-23_transcription.txt` (the groups line by line), `luxembourg-1710-05-23_decryption.txt` (word by word: lines, groups, key values, word, status, note), `reading.md` (the letter as sentences, with the contemporary decipherment printed after it), `translation.md`.

| part | cipher words | sure | probable `{x}` | restored `[x]` | unresolved | sure share |
|---|---|---|---|---|---|---|
| lines C1-C27 | 175 | 156 | 17 | 0 | 2 | 0.891 |
| lines U1-U10 | 61 | 38 | 17 | 1 | 5 | 0.623 |
| whole letter | 236 | 194 | 34 | 1 | 7 | 0.822 |

**Maintainer review (round 6, 4 Dec 2026): a stricter measure.** The key is a model's proposal and no part of it was tested blind, so a value that only the alignment supports is not independent of that proposal. Of the 194 sure words, 52 entries of `luxembourg-1710-05-23_decryption.txt` contain a group seen only once (status "single" or "uncertain" in `key.tsv`, value taken from the gloss between two sure groups), all in C1-C27; they are agreement with the gloss and nothing more. Counting only entries whose groups are all "sure" in `key.tsv`, the whole letter stands at about 142 of 236 words (0.60) and C1-C27 at about 0.59. The contributor's count (0.822) is kept as the headline because it is what the rule of 19 Nov defines for a decipherment aligned on a period gloss; both are below the 95 % bar and the class is the same, read in part. The counts are entry counts re-measured by the reviewer; the contributor's word totals (236, 34 probable, 7 unresolved) count estimated words in the two unread passages and in multi-word entries, and were not rebuilt entry by entry.

A word is sure when the key, the contemporary decipherer and the context agree. **This is agreement with the gloss, not an independent test of the key**, which was rebuilt from that gloss. A name code counts as one word; the two numbers in clear are not counted. The count is below the 95 % read bar, so the letter is "read in part", although the period decipherment gives the text in full: what is not sure is how far the cipher itself, decoded with the rebuilt key, supports it, and above all in U1-U10.

Two passages of the cipher are not read:

- U1-U2, 12 groups (297 233 12 394 5 449 100 394 5 46 407 51). The gloss reads "nous croyons aller à eux avec de grandes forces". The cipher reads "nous vo-y-ant" (9 = vo, as in "l'a-vo-it"), then these 12 groups, then "et avec de grande(s) for-ce(s)". The decipherer put down something other than what was enciphered here, or the encipherer changed the sentence.
- U10, the last 4 groups (108 13 313 174), after "qu'on ne l'avoit c-r": they do not give the "u" of "cru". End of sentence, padding or nulls; not settled.

Other places where the cipher departs from the gloss (the decipherer tidied rather than transcribed): "qui la doit conduire" (gloss "doivent"), "et on croit", "il s'attend de quelque costé" (no "que"), "qu'il les trouvera", "les troupes des ennemies" (gloss "troupes ennemies"), "un avant-chemin" (gloss "l'avant-chemin"), "les demi-lunes" (gloss "des"); one extra group in C1 (227) and one in C8 (96). Two re-readings of the gloss itself are supported by the cipher: "mais il dit estre" (first read "il est") and "que les leurs soient" (first read "qu'elles leur soient"). "cent cinq(uan)te six" in the gloss is confirmed by the figures 156 in clear.

## Transcription doubts

The scans are for private use and are not in the repository; the checks below are the contributor's agents', not checked by a person on the images.

- 127 or 137 or 177 (C18, first group, after "grande arm-") - read: 127; checked: image, decode; an ink blot covers the middle figure; the transcriber read 127 (177 possible); the key proposes 137 = e, which gives "armée" as in C4 (1 137), while 127 = st only in U7 ("re-st-e"); left as 127 in the transcription and counted probable ({armée}); to check on the original
- blot between 428 and 392 (U8) - read: no group; checked: image, decode; an ink blot, no figure seen under it; the decode runs on without a gap (fait espérer)
- 474 (U3, last group) - read: 474; checked: image, decode; read as three figures; in-fe-r-ieur-es fits
- none other flagged by the transcriber; the 12 + 4 unread groups were not re-read on the image after the key was found

## Prior work

Nothing on this letter in `catalogue.json`, `research/leads.json`, the targets or the open pull requests (main 64a0ad9f, 3 Dec 2026), apart from our own unfiled lead list (ccfr-chrome-2-2026-11-14, candidates.json item 1). No edition or mention of the letter found by web search (3 Dec 2026). The contemporary decipherment on the letter is credited as prior solution.

Related targets, not used here: `villars1710` (Villars to Polignac, camp of Arleux, 1 June 1710, 173 groups, values 3-560, not read) and `geertruidenberg` (Torcy to the Geertruidenberg plenipotentiaries, 3 April 1710). Both belong to the same campaign and negotiation. The key of this folder has **not** been tried on them.

## Remaining gaps

- U1-U2, 12 groups not read - blocker: open-codes; the gloss says "croyons aller à eux" here, the cipher begins "nous vo-y-ant"; most of the 12 groups are single or unresolved.
- U10, last 4 groups (108 13 313 174) - blocker: open-codes; they do not give the "u" of "cru"; end of sentence, padding or nulls.
- 13 uncertain values and the conflict on 397 (ven/ten) - blocker: too-short; one letter of 427 groups gives too few occurrences.
- C18 first group, 127 read under a blot, 137 proposed by the key - blocker: needs-physical-access; a check on the original or a better image.

## Escalation

- [n/a] siblings: no DECODE record for this letter; both pages of the letter are transcribed; the other pieces of the fonds Delloye (liasse 23) have not been seen; asking Le LABO about other ciphered pieces is the next step.
- [x] clear-pages: the clear opening and the clear closing (another hand) were checked: they are the writer's own clear, not a decipherment; the decipherment is the one written above the cipher, and it covers the whole cipher.
- [n/a] known-keys: no key of this series, archive or correspondent is known to us; the related targets villars1710 and geertruidenberg are other codes or unread, and are kept for a frozen test rather than tried here.
- [x] print: web search of 3 Dec 2026 (chevalier de Luxembourg, 1710, lettre chiffrée, Delloye, Cambrai): no edition or mention; the British and imperial calendars in the list do not cover French army letters.
- [x] key-rebuild: key extended from what reads by anchored Gibbs/annealing segmentation and group-by-group reconstruction (Claude Fable 5.2, one API run), 198 groups.
- [x] retry: every unread group and doubtful reading was retried with the full key in the same run (9 = vo gives "nous voyant" in U1; 394 = bo or a; 108 and 13 at the end of U10) and graded probable or unresolved; the 12 + 4 groups stay open.

### Independent test (not done)

- The key is not validated: the whole letter was used to build it. A blind test needs another letter in the same cipher: other pieces of the fonds Delloye (liasse 23), SHD A1 for 1710, or the Correspondance politique Hollande / Geertruidenberg at the Affaires étrangères. If the addressee is Polignac or Huxelles, `villars1710` (Villars to Polignac, 1 June 1710) is a candidate; a test there should be frozen before the key is applied (key.tsv as committed here).
- A person should re-read, on the original, the C18 blot, the 12 groups of U1-U2 and the end of U10.

## Credits and tools

- Brice Dudout obtained the scans from Le LABO under a private-use agreement, chose the target and set the rules (no image, Daniel Bourdeau's 95 % rule). He has not re-read the reading.
- Claude Opus 5.5 agents: transcription of the groups and of the gloss, the first (failed) attempt, the word-by-word decryption file, the counts and this write-up.
- Claude Fable 5.2 (Anthropic), one API run of 3 Dec 2026: the continuous alignment, the key, the reading of U1-U10 and the in-sample measures. Independent of the Opus attempt; not reviewed by a person.
- Le LABO, Cambrai (D. Herbert): scans of Ms 49.

Ruling, 4 Dec 2026 (maintainer's delegation): the Fable key proposal is not an independent check, so the figure of record is the stricter 0.60 (profile `fraction_read`); the contributor's 0.822 stays here as his own count. Class unchanged: read in part.
