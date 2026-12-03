# villeneuve1737maurepas — readings of the two undeciphered letters (Archives nationales, AE/B/I/414)

Key: K2 (key.tsv, column value_K2; frozen before decoding, prereg/PREREG-2-reading.md). Transcription: transcription.txt (two blind passes + blind arbiter, blind/). Mechanical decode: decryption.txt (`·` = null 318, `*n` = code not in the key, `?` = weak code or unsettled digit).

Count by rule #728 (tools/count728.py, output count728_detail.txt): each decoded line is cut into words over a lexicon (words of the period glosses, of the clear text of the two letters, and tools/lexicon-extra.txt); a word is SURE only if all its groups are supported key values (status S) with an agreed transcription and the decoded string is that word exactly. Markup in count728_detail.txt: plain = sure; {x} = word with a weak value or unsettled digit (hole); ‹x› = stretch that does not segment into words (holes: one per started 5 letters); ‹[G]› = gutter loss (one hole). Values fixed from target context are never used. Nine groups marked `!` in transcription.txt were settled by the blind sign check of 23 Nov 2026 (NOTES.md, Sign check, 23 Nov 2026); the count was redone with them (T1 106 -> 108, T2 348 -> 355 sure words; the two figures before the check were 0.416 and 0.415).

| letter | cipher groups | sure words | holes | cipher words | read (sure / cipher words) |
|---|---|---|---|---|---|
| T1, 18 Feb 1737 (0060-0062) | 350 | 108 | 147 | 255 | 0.424 |
| T2, 2 Apr 1737 (0092-0096) | 1194 | 355 | 486 | 841 | 0.422 |

Both: **decoded, not read**. This is Daniel Bourdeau's class of 1 Dec 2026: the decode builds sentences only in the opening clause of each letter and in a few clauses of T2.

The "read" column is the **upper bound of a mechanical count**, not a share of text read. The counter takes syllables for words: of the 463 "sure" words, 318 have one or two letters and only 75 have four or more. For example, `‹po› se si on de` (possession) counts as three sure words.

Some long fitted values (e.g. 54 lation, 22 uelila) are surely wrong.

## What can be followed (sense, not counted; fragments, not a continuous reading)
Words below are from the decode; words in [ ] are restorations from the clear context or from obvious spelling, not counted as read.

**T1, 18 Feb 1737.** The cipher opens: "... que la Porte est dans l'[intention] de faire avec le Roy de[s deux] Siciles [un] traité de commerce ...", then "... la Porte ... paroit avoir ce traité a[vec] ..."; further: "... avec [la Co]uronne ... [di]minuer ... par ... avantage ... qu[e] nous produit ce ..." and "... notre navigation ...". The clear text in between says the treaty "ne puisse pas être préjudiciable à notre commerce en ce qui concerne les marchandises que nous portons en Levant ou que nous en retirions", speaks of (Neapolitan) ships "étant reçus dans les ports des états du Grand Seigneur", and ends with "qui certainement ne feroient aucune difficulté d'entrer dans ses vues" and "Je rends également compte de cette affaire à M. le Garde des Sceaux et je me conformeray aux instructions qu'il vous plaira de me donner à ce sujet."

**T2, 2 Apr 1737** (clear opening: "Par ma dépêche du 18 février dernier j'ay eu l'honneur de vous informer que"): "les [ministres] de la Porte estoient dans l'[intention] de faire avec [le Roy] des Siciles [un] traité ...", "... une conférence ...", "il me fut demandé si ce traité seroit ...", "... les Napolitains ...", "... du Roy de[s deux] Siciles ...", "... dans les ports de sa ...", "... des consuls ...", "... qu'il seroit à propos de faire ...", "... la Porte n'avoit ...", "... que l'on feroit avec eux ...". Clear: "que cependant il me paroissoit que ... et que la manière ... je crûs devoir tenir ce langage; il seroit à souhaitter que ...". Then "... [ce] traité ... se fera avec [le Roy] des Siciles ...", "par rapport à la ...", "les [ministres] de la Porte, ayant communication d'un mémoire que ...", "... à la [médi]ation de[s] [pu]i[s]sances maritimes qui auroient pu profiter de cette occasion pour se procurer des avantages contraires ...", "... nous sommes en quelque ...", "... le Grand Seigneur ... du Roy des Siciles ...", "... au pr[ès] de la cou[r] de Naples ...", "... on fera auprès de la [cour] ... luy sera présentée". Clear: "il n'a pas été parlé dans cette conférence ... mais il y a lieu de croire qu'on donnera des ordres ...", cipher "... à la cession de cette ..." The letter ends in clear with the fire at Constantinople in the night of 29 to 30 [March] and the wreck of captain Cyprien David between Milo and l'Argentière.

## Historical gist (short)
Villeneuve warns Maurepas (secretary of state for the Navy, in charge of Levant trade) that the Porte means to conclude a treaty of commerce with Charles of Bourbon, King of the Two Sicilies, which could admit Neapolitan ships and trade into Ottoman ports to the detriment of French Levant commerce; on 2 April he reports a conference in which he was asked about the treaty, the line he took, and the risk that the maritime powers would use the occasion to gain advantages. (An Ottoman–Neapolitan treaty of peace and commerce was eventually signed in 1740.)
