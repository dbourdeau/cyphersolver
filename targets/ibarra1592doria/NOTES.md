# Diego de Ibarra to Prince Doria, Paris, 26 November 1592 (BnF fr. 3641 no. 47)

Status: read. 507 of 521 cipher words by the strict count (97.3%); 503 (96.5%) without the clear copy. This is one of four copies of the same letter. The other three, nos. 48-50 to the count of Olivares and the duke of Sessa, are in another cipher and have their own folder, [`targets/ibarra1592/`](../ibarra1592/NOTES.md) (1,809 of 1,848 words). The comparison of the four copies is there.

Of the 521 words, Tomokiyo's published table alone gives 451 (86.6%), values from the period gloss 40 more, spellings in nos. 48-50 12, and the clear copy 4. So the letter passes 95% only with nos. 48-50, which show the letters x and z and one code: without them and the clear copy 491 words are read (94.2%).

**The text was already known.** A decipherer of the time wrote it over every line of the letter (`gloss_no47.txt`). Tomokiyo published the key, presumably worked out from this gloss. A clear copy of the time survives (BnF fr. 3982 no. 84). New here: the cipher sign by sign, some values, and the origin of the clear copy.
Key state: Tomokiyo's table, with x, z, j, *ch*, doubled letters and five codes added (`key.tsv`).

## How the cipher works
Each letter is replaced by another, and a small mark adds the vowel after it: a cross above adds a, a cross at the lower right e, a ring above i, two dots o, one dot u. Dukes and "Your Excellency" have codes.

The trap is the gloss. The decipherer's own slips stand over the line, so the signs have to be followed and not the words above them.

Line 21, checked on the photograph:

| signs | f. s z p y: | e' u: y | s f+ e° a: |
|---|---|---|---|
| values | nu e s t ro | ma yo r | e ne mi go |
| English | our | greatest | enemy |

## What was happening
The Catholic League held Paris against Henri IV, whom the letter calls "the man of Béarn". Ibarra, Philip II's man there, reports that the duke of Parma's army is on the march. Parma never came: he died at Arras about a week later. The sources, with pages, and the people named are in `../ibarra1592/NOTES.md`.

Doria was in Genoa: his own letters to Ibarra that month are dated from there and from Pegli (fr. 3641 nos. 35 and 39, in Tomokiyo's list). The leaves seen here do not name the man addressed. "Doria" is from the heading of the clear copy and from Tomokiyo.

The sheet is marked "Dupp.da", a duplicate. No first copy of Doria's letter is in Tomokiyo's list of fr. 3641. His copy is in another cipher than the other three, presumably because he held another key.

Not known: how the French got the letter, and whether the original arrived.

## Document
Bibliothèque nationale de France, Français 3641 (Gallica btv1b52508089f), no. 47, f. 103r-v (views 223-224); glossed throughout at the time. 1,311 cipher groups, 6 of them lost in the gutter. It is not in CATALOGUE.md.

## Where each value comes from
This table counts sign groups, not words. Each group is given to the first source that supplies its value (`key.tsv`, `decrypt.py`, `COUNTS.json`). Shares are cumulative.

| source | groups |
|---|---|
| Tomokiyo's published table | 1,247 (95.1%) |
| + the period gloss over the letter | 1,285 (98.0%) |
| + words spelled out in nos. 48-50 | 1,295 (98.8%) |
| + the clear copy ("Your Excellency" only) | 1,297 (98.9%) |
| + damaged signs, read with the other copies | 1,304 (99.5%) |
| lost, or no value | 6 and 1 |

Groups give a kinder figure than words, because one unread sign spoils a whole word. `count_words.py` gives each word to the latest source it needs. A word with any lost, slipped or unexplained sign is a hole.

**What this letter gives the other three.** It spells out words that nos. 48-50 write as codes, sixteen of them needed there: see "What no. 47 changed" in `../ibarra1592/NOTES.md`.

**Two codes for a duke.** 47 is used for Parma, Feria and Joyeuse, and 52 stands where nos. 48-50 have *pol*, which is the duke of Mayenne (evidence in `../ibarra1592/NOTES.md`, "People and places"). The gloss has Parma at 52; we take that as the decipherer's guess, since the cipher there has only the code.

## Test of the key
Cipher against cipher (`../ibarra1592/check_no47.py`). This letter, decoded with Tomokiyo's table and nothing else, is compared with nos. 48-50, decoded without any value from this letter or the clear copy. In runs of three letters or more, 89.5%, 90.1% and 89.6% of nos. 48-50 match. With the letters of this key shuffled 200 times the match is 5.1% on average and 24.2% at best; with the numbers of no. 48 shuffled, 28.2% and 34.0%.

## The clear copy
The clear copy (`../ibarra1592/clear_copy_fr3982.txt`) was made from the glosses written over this letter, not from the cipher or from a Spanish draft. In 38 places the gloss departs from its own cipher in more than spelling; in 27 of them the clear copy's first hand has the same mistake or a worse one (`clear_copy_and_gloss.tsv`). It has "cepia" for *cerca*, "nadar" for *añadir*, "tayo" for *atajo*, "novemendo" for *no veniendo* and "hara" for *para*. It first repeated the "son son" of the letter, and the second "son" was struck out. "Ten thousand" shows the direction: the cipher has *diez mill*, the gloss "die mill", the copy "dres mille". The other 11 are slips a reader mends by the sense. So the clear copy is no witness against this cipher, and where its second hand mends a word it does so by the sense: "lo mejor" and "Dixo", where the ciphers have *lo mas* and *dize*.

## What was known before, and what is new
- **At the time.** A decipherer read the letter throughout; the clear copy followed, and a second hand mended it.
- **S. Tomokiyo** published the table of this cipher, which he calls the 1592 Doria cipher (cryptiana).
- **Satorunet** first read most of the same text, from no. 50 with the clear copy (https://satoru.net/crypt/ibarra1592/, October 2026).
- **New here, as far as we know:** the sign-by-sign transcription; x, z, j and the marks for *ch* and doubled letters; and the origin of the clear copy.

## Conventions
`*...*` marks "Your Excellency", the one code that rests on the clear copy. The reading keeps the spelling the key gives; word division, capitals and punctuation are ours. `{...}` is in clear in the letter and is not counted. `[...]` is not read. Signs are written as explained at the head of the transcription. `replay.py` checks the reading against the unedited output.

## Second reading
An AI reader who had not built this folder transcribed 12 of the 36 lines (460 groups) without sight of the first transcription. Of the letters 454 are the same, and there is one real difference (L34 "alli", loop over d), corrected. The gloss covers many of the marks above the letters: the second reader saw no mark in 33 places where we have one, and called others weak evidence. Five other signs differ at blots or at the binding. The letters under the marks are not in doubt, and nos. 48-50 give the same words.

The transcription was frozen before decoding; seven places were then corrected on the image (`transcription_corrections.tsv`). **Marks that cannot be seen.** Every mark flagged as doubtful or hidden was then looked at once more on enlarged crops. Where no trace shows, the sign is written without the mark and the word is a hole: "campana" (L14). In the other words a trace of the mark shows beside or under the gloss. The second reader could see the gloss, so those lines were blind to our transcription but not to the sense. The first reader knew the text beforehand. The other lines have one reader. No person has checked anything here.

## Transcription doubts
- a? (L6, "y") - read: a, which is g; checked: image, decode; the sense needs u, the letter y, and the gloss has nothing; counted as a hole.
- 4 q° z+ (L6, "avise") - read: as written; checked: image, decode, transcription; the ring over q lies under the gloss "uise" and was seen by both readers.
- n' (L29, "solenizado") - read: n', which is *ca*; checked: image, decode; clear; taken as a slip for z and counted as a hole.
- h' f' (L14, "campana") - read: h, f; checked: image, decode, transcription; no cross can be seen under the gloss; counted as a hole.
- d' (L22, "la") - read: d'; checked: image, decode; two readers saw no cross; brown ink of the cipher shows under the gloss "a" on an enlarged colour crop; counted as read.

## Remaining gaps
- 8 words with a sign lost or cut at the binding (en, presos, tiempo, Xatra, Bearne, ynfanteria, venida, consigo). The other copies supply the sense - blocker: needs-physical-access; the leaves, or photographs with the binding opened.
- L14 "campana": two marks hidden by the gloss - blocker: illegible on Gallica; a photograph that separates the inks.
- Five words with a slip of the writer or a doubtful sign (y, son, los, mas, solenizado) - blocker: no-key-material; the signs are plain and nothing outside can lift them.
- Which Mansfeld is meant - blocker: no-key-material; Ibarra's other letters at Simancas, not searched (see Escalation).

## Escalation
- [x] siblings: the three other copies (`../ibarra1592`), compared; Tomokiyo's lists of fr. 3641 and fr. 3977 show no fifth.
- [x] clear-pages: the gloss transcribed whole (`gloss_no47.txt`); fr. 3982 ff. 175v-176v transcribed (`../ibarra1592/clear_copy_fr3982.txt`).
- [x] known-keys: Tomokiyo's table of this cipher.
- [x] key-rebuild: x, z, j, *ch*, the doubling mark, the null mark and five codes added to the table (`key.tsv`).
- [x] retry: every doubtful sign looked at again on enlarged crops, 21 Dec 2026.
- [ ] print: one web search found no printed edition. Simancas (Estado K) not searched: its portal, PARES, refused our requests on 11 Dec 2026 and was not tried again.

## Sources and credits
- Images: gallica.bnf.fr / Bibliothèque nationale de France, Département des manuscrits, Français 3641 and 3982. Not included here.
- S. Tomokiyo, "Spanish Cipher (1592-1593)" and the pages on fr. 3641, https://cryptiana.web.fc2.com/.
- Satorunet, https://satoru.net/crypt/ibarra1592/.
- `targets/ibarra1592`: nos. 48-50, the same letter in another cipher; this folder was split from it on 22 Dec 2026, one key to a folder.
- Work by Andrew Beling with AI agents (Claude Opus 5.6), 21 Dec 2026; second reading by another AI agent.
