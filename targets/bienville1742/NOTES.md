# bienville1742: Bienville to Maurepas, New Orleans, 18 June 1742, the passage in cipher on the empty warehouses of Louisiana

Status: read, under the floor for short texts (Andrew Beling, with AI agents, 26 Dec 2026). Three lines, 32 numbers, 7 cipher words: 5 of 7 from the image and the key alone, 2 holes (the floor allows 2 in a text of fewer than 40 cipher words). The other two run into the binding: *de* and the *ro* of *chaudrons* rest on the visible digits, the key and the sentence. No person has checked the transcription.

[Reading](texts/reading.md) · [English](texts/translation.md) · [unedited output of the key](texts/decryption.txt) · [key](key.tsv) · [the deciphered letter the key comes from](key_source/feb_18_1742.tsv)

> Le navire l'Andromède qui doit nous apporter le suplement des marchandises destinées pour la traitte n'est point encor arrivé; ce retardem[ent] m'inquiette d'autant plus que nos magazins sont denués de marchandises **entr'autres [de] fusils, chemises, chaud[ro]ns et couvertes.**

> The ship Andromède, which is to bring us the additional goods meant for the trade, has not yet arrived. This delay worries me all the more because our warehouses are bare of goods, **among others guns, shirts, kettles and blankets.**

(Bold = in cipher.)

**What is new and what is not.** The clear text already says that the warehouses were short of goods. The cipher names them. The printed English edition leaves the passage out; its note says that, according to the copyist, there is a passage in cipher here that has not been deciphered. The key is not our discovery in the sense of a code broken from its numbers: clerks of the ministry wrote the decipherment beside other letters in the same volume, and we took the values from there.

## The document

- Archives nationales d'outre-mer (ANOM), Aix-en-Provence, COL C13A 27, ff. 75-77; the cipher is on f. 76v, image 152 of 411. [Record of the letter](https://recherche-anom.culture.gouv.fr/ark:/61561/bo755b2x11i), [the volume](https://recherche-anom.culture.gouv.fr/ark:/61561/664435.2269367/daogrp/0). In the viewer, image = 2 x folio - 1 for a recto, 2 x folio for a verso.
- Jean-Baptiste Le Moyne de Bienville, governor of Louisiana, to the comte de Maurepas, secretary of state for the navy and colonies.
- ff. 76r and 76v were read on the open viewer. No image or crop is copied here.
- In English: *Mississippi Provincial Archives, French Dominion*, vol. III (ed. Rowland and Sanders, 1932), pp. 769-771. The passage is represented by dots, with note 1 on p. 770.

## How the cipher works

A code of numbers from 1 to about 499. A number stands for a letter (366 s, 61 t, 71 n), a syllable (151 re, 327 co, 270 ch) or a word (333 homme, 481 commandant, 490 la Caroline). Points divide the numbers; nothing divides the words. The writer leaves most of a letter in clear and turns to numbers for what matters. *Et* is often left in clear, as `&`.

187 values are recovered. Some common letters have two numbers (353 and 366 s, 61 and 352 t, 60 and 354 p). Sorted by number the values show no alphabetical order, so the ministry probably had one list for writing and another for reading. No null was found.

## Where the key comes from

Bienville's letter of 18 February 1742 (same volume, ff. 38-42) has 132 lines in this code, ff. 38v-42v, with a decipherment in another hand beside or above every line but one. MPA III prints it in English (from p. 758) from that decipherment.

1. **Two transcriptions.** Two AI agents copied the numbers separately. The 1,555 numbers that are whole in both copies all agree. They differ only in how much they saw of numbers that run into the binding ([key_source](key_source/feb_18_1742.tsv), [the other copy](verification/feb_18_1742_other_transcription.tsv)).
2. **Values.** The words of the decipherment were divided over the numbers. 1,556 numbers are whole in the copy used. For 1,552 of them the key has a value that agrees with the decipherment, apart from spelling and two places where the clerk's wording is freer than the numbers (f. 40v, 17, *pust* for *put*; f. 41v, 16, *ces convoys* for *leur convoy*). Three are slips of the writer, plain on the image: 229 *te* where *avec* (225) is meant (f. 39r, 5), a second 219 *al* where 215 *li* is needed in *alliés* (f. 40v, 15), 71 *n* for 195 *i* in *Illinois* (f. 41r, 16). 221 in *alliés* has no value. 251, once, stands for *on*, elsewhere 231.
3. **The same values by program.** `verification/align.py` is given only the numbers and the decipherment, no value. It divides the words by itself. It finds all 23 values used on f. 76v, the same as ours. Over the whole key it agrees in 152 of 187 values, and in 97 of the 99 that occur three times or more; the rest are mostly numbers used once, where it cuts the words at another letter (`verification/align.txt`).
4. **Page by page.** A key made by that program from eight pages decodes the ninth (`verification/heldout.py`). Over the nine pages it needs 904 corrections in 3,110 letters, cut numbers and abbreviations included; the same keys with their values shuffled need 3,399 on average. The values carry from page to page.
5. **A later letter.** ff. 83r-83v of the volume have 135 whole numbers in the same code, also deciphered. The February key has a value for 129 of them. By the checker's count 125 agree, among them four loose matches (209 *ce* twice in *cinq*, 447 *na* in *reconnoitre*, 172 *si* for *s'y*); without these it is 121. The four that do not agree: two slips of the writer (142 *fo* for 182 *ri*, 400 *fa* for 490 *la Caroline*), one faint figure (140 or 146), and *en* where the clerk wrote *et*. Examples: *vi-r-..-ni-e*, *in-fo-r-ma-tion-s*, *p-re-te-n-da-n-t que leur li-mi-te-s* (`verification/later_letter_test.txt`).

6. **A checker who had not seen the key.** Another AI agent worked out the values from the February letter, copied and decoded f. 76v, and counted ([its report](verification/key_check.md)). It has the same 23 values, the same reading and the same count, 5 of 7 from the image alone and 7 of 7 with the sentence. It corrected two rare values (69 *ruine*, 296 *commerce*). The program had led us to correct five others (133, 159, 243, 362, 400). The passage uses none of the seven.

These are checks made by us after the key, on texts whose decipherment we had seen. They were not frozen and published beforehand. f. 76v itself was read with values from the February letter only.

## The two cut numbers

- **End of line 1: `3`, the rest in the binding.** Of the 39 known values that begin with 3, only 30 *de* gives a phrase: *entr'autres de fusils*. More than half of the numbers from 300 to 399 are unknown to us, so the image does not exclude a one-number noun for a further article (*entr'autres ..., fusils*). Nothing points to one.
- **End of line 2: `24`, a third digit in the binding.** 243 *quitte*, 245 *ro* and 246 *vo* are the only values known. *chaud-ro-n-s* is the one word; *chaudières* is excluded by the 71 *n* that follows. If the second digit were a 1, which is barely possible, no value from 210 to 219 fits.
- Up to two more digits per line could be hidden. The sentence runs on without them.

## What was happening

**The ship.** On 18 June the Andromède, with the additional goods for the Indian trade, was overdue. On 5 August Bienville wrote that word of its arrival had just come and that it ended a serious shortage of goods for the Indians (MPA III, p. 771). That agrees with the sentence here, clear and cipher. It does not name the four articles.

**Why these goods.** Guns, shirts, kettles and blankets were what the French gave and sold to their Indian allies. Bienville's policy was to hold the Choctaw to the French side against the Chickasaw, who traded with the English. His weak point was that France could not match English goods in supply or price (C. E. O'Neill, ["Le Moyne de Bienville"](https://www.biographi.ca/en/bio/le_moyne_de_bienville_jean_baptiste_3E.html), *Dictionary of Canadian Biography* III; Kevin Harrell, ["Chickasaw Wars"](https://64parishes.org/entry/chickasaw-wars), *64 Parishes*, 2024). In the same letter he tells Maurepas that an epidemic had kept the Choctaw from marching in force that spring, and that English traders were quarrelling with the Indians near the Alabama post.

**Why in cipher.** He does not say. We suppose that he feared the letter might be taken at sea: England and Spain were at war, and the next paragraph reports Admiral Vernon's fleet at Jamaica at the end of March. A colony without guns for its allies was also worth hiding from those allies. France and Britain were not yet at war with each other.

**The governor.** Bienville had asked in 1740 to go home for his health. Maurepas agreed in October 1741, and in March 1742 Bienville learned that he would be replaced. Vaudreuil arrived in May 1743 (O'Neill).

**The February letter.** Its cipher tells of the raids that Bienville had set the Choctaw to make on the Chickasaw, the neutrality of the Alabama nations, the presents from Carolina that the Kawita refused, a Cherokee attack on a French boat near the mouth of the *ouabache* (the printed edition has Wabash), and his order to the Choctaw to waylay an English convoy in return.

**The later letter.** ff. 83r-83v report five Englishmen taken above Natchez in two bark canoes, sent to explore the rivers from Virginia to the Mississippi. We take them for the party of John Howard of Virginia, but have not checked it. We opened only this leaf of that letter and do not give its date or writer.

## Other codes compared

- The key is not Kerlérec's of 1759 ([kerlerec1759](../kerlerec1759/NOTES.md)) nor either of Villeneuve's of 1737 ([villeneuve1737](../villeneuve1737/NOTES.md), [villeneuve1737maurepas](../villeneuve1737maurepas/NOTES.md)): the same numbers have other values.
- It is not the code Maurepas used to Spain in October 1733, published by S. Tomokiyo from letters and a reconstruction supplied by Alexandre Pillon ([Cryptiana](https://cryptiana.web.fc2.com/code/maurepas.htm)). That one also has 500 numbers, but its syllables stand in alphabetical order by tens.
- The 20 commonest values were put to the key files of this repository that hold at least 8 of these numbers (246 files with *key* in their path and under 300 KB, 26 Dec 2026; `verification/compare_keys.py`). The best match is 3 of 19, which is chance.

## Prior work

- No decipherment is written on or beside the passage on this copy.
- MPA III, p. 770 n. 1, reports the copyist's statement that the passage has not been deciphered.
- Maurepas's office had the code and very probably read the passage. We have not found its decipherment.
- Web searches on 26 Dec 2026 found no later reading. In this repository (main ce4a1cf6643, targets, leads, catalogue, issues, open pull requests) nothing on this letter. DECODE and HCPortal were not searched. We make no claim of priority.

## Transcription doubts

- `3?` (line 1, last) - read: 30, de; checked: image, decode, transcription; one digit visible, the rest in the binding. See above.
- `24?` (line 2, last) - read: 245, ro; checked: image, decode, transcription; two digits visible. See above.

Outside the cipher: in `retardem[ent]` (clear text, f. 76v, line 1) the end is in the binding.

## Remaining gaps

None in the sense: every word reads.

- The hidden digits of the two cut numbers - blocker: needs-physical-access; the leaf seen with the binding opened, or a duplicate of the letter, would show them. Bienville sent some letters twice: he enclosed a duplicate of his last letters with this one. We know of none of this letter.
- About 310 numbers of the code that neither letter uses - blocker: no-key-material; the code book, or more letters of 1741-1743 with a decipherment, would give them. The passage does not need them.

## Escalation

- [x] siblings: ff. 38v-42v and 83r-83v transcribed. The other letters of the volume were not all opened.
- [x] known-keys: see "Other codes compared".
- [x] print: MPA III for February, March, June and August 1742.
- [x] key-rebuild: 187 values with places.
- [x] retry: a second transcription, and the binding edge again at higher magnification: nothing more can be seen.

## Who did what

Andrew Beling, with AI agents. The agents found the lead in the printed note, read the pages, made the key, tested it and wrote this folder. Andrew Beling set the task and the rules. The second reader and the checker of the key were separate agents of ours.

## Files

`decode.py` replays the key and prints the counts; `replay.py` is the adapter for `docs/_replay.py`; [verification/README.md](verification/README.md) lists the tests.

`docs/_validate.py` says "too short" (30 numbers). `docs/_check_reading.py` gives 0.5: one of the two sentences has four words its list does not know, *inquiette*, *magazins*, *denués* and the end of the marked *chaud[ro]ns*.
