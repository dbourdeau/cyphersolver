# BnF Arabe 2828, ff. 76v and 139r-142v: hidden ingredients in signs, in al-Aqsara'i's war manual

Status: read in part (15 of 19 cipher words, 79%, given by the key and sure; two more are corrected, one is a suggestion, and one has a joined sign that occurs once). Not checked by a reader of Arabic.

The digits on ff. 80v and 82v of the same volume are a different cipher with its own folder: `targets/arabe2828/` (description of the volume, author and copies there).

## What it is

- Nineteen words in signs inside clear recipes: tempering steel (f. 76v), the chapter of "stratagems" with fire (ff. 139r, 141r) and the chapter of poisonous smokes (ff. 141v, 142r, 142v).
  Views 77, 137, 139, 140 and 141 of Gallica btv1b11001776g; pencil foliation.
- They cover sulphur, magnet, two plant waters, a shrub, the blood of people, donkeys' hooves and a viper. Other ingredients in the same recipes are in clear.

## The cipher

One sign for each letter (`signs.tsv`, 30 shapes, 101 signs). Two sources mixed:
- 49 of the 101 signs are abjad digits: 2 with one dot = 20 = ك, 2 with two dots = 200 = ر, 5 with one dot = 50 = ن, 6 = 60 = س, 7 = 7 = ز, 7 with a dot = 70 = ع, 8 = ح, 9 = ط ص ظ, 1 with dots = ق غ. On f. 76v
  the dots are mostly there; on ff. 139r-142v many are left out (3 = 30 = ل, 6 = س). A 2 for ر there gets a tail instead of dots.
- The rest are invented signs (a trident for ا, a cross with dots for ي, an open hook for ف) or plain letters standing alone (ب ت ح م و ج). On f. 76v a small circle stands for م and, with a dot, for ل and م;
  the dotted circle also stands after القرظ and after الكزبره, apparently closing the word (not copied in `words.tsv`).

## How the key was found (24 Dec 2026)

- No key in the volume. "خذ من" (take of) before the signs and "the melted ..." on f. 141r suggested sulphur; كبريت fits five places, اصفر (yellow) follows. Then حوافر (hooves) of donkeys, head of a viper, magnet stone,
  coriander and blue. These were read before another copy was opened.
- BL Or 3631 (15th c.) has every one of these words in letters: it confirmed them and settled الناس and the first word of f. 76v. The edition of 2009 and Add MS 18866 (1371, images 0301 and 0302, for f. 76v) also have them in letters.
- That most of the signs are abjad digits was seen only while writing this up.
- **The first word of f. 76v:** the letters are ا ل ق ر and a 9. Or 3631 has القرص, the 1371 copy and the edition (p. 274) القرض. 9 is ص or ظ, not ض. القرظ, acacia pods used in tanning, suits a tempering water of astringents
  (it goes with white vitriol in the other copies; 2828 has "white glass", الزجاج for الزاج) and is taken here; a guess about the meaning, not about the sign.

## How the method is classed

The key came from the clear recipe text around the signs, so it is entered as "key recovered based on adjacent plaintext" (review of 24 Dec 2026). No clear copy of the words themselves was used for the first values.

## Tests

- 16 of 19 words are the key's output with nothing changed; 2 are corrected (المسحوق lacks its ل and has a 9-like sign for م; الناس lacks its second ا); 1 is partly unread.
- 13 of the 19 words were seen in letters in the edition of 2009 (search extracts, pp. 274, 415, 419, 420, 421), and all 19 in Or 3631 (ff. 137r, 144r-145r, 213v-217r).
- The n-gram test (docs/_validate.py) is underdetermined: 100 signs of drug names in 29 shapes are too few. The evidence is the other copies, not the score.

## Already published?

The plain words have been in print since 2009 at the latest (Dar Kanan, Damascus, ed. Khalid Ahmad al-Mulla al-Suwaydi), because other copies write them in letters. No mention of signs in this copy was found: the BnF record and web searches in
English and Arabic (24 Dec 2026) say nothing of it. New here: the key, and that the scribe of 2828 or of its model hid these words. Not on DECODE. Not seen: Lutful-Huq's thesis (London 1955), Debbie Cox's study.
Compared by eye with the alphabets of BnF Arabe 1224 and Arabe 2698: no match. Not compared with the Jildaki alphabet (Arabe 2340, 6683) or Penn LJS 455.

## Transcription doubts

- joined sign in "the shrub al-k..j" (f. 141v) - read: not read; checked: image, decode, transcription; a trident with a long loop, once; the edition has اكن there
- first sign group of f. 139r (end of the title line) - read: cancelled false start; checked: image, decode; a trident and a struck 3, and the recipe starts again on the next line
- 9 in المسحوق (f. 139r) - read: m; checked: image, decode, transcription; like the 9 two signs earlier but with a closed head, perhaps a plain م
- dotted circles after القرظ and الكزبره (f. 76v) - read: word marks; checked: image, decode; the same sign is ل and م inside the line
- 1 with dots in مغناطيس (f. 76v) - read: gh; checked: image, decode, transcription; two or three dots, 1000 needs three
- 5 in الناس (f. 142r) - read: n; checked: image, decode, transcription; without the dot that 50 has on f. 76v

## Reviews

- 24 Dec 2026, Claude (the model that made the reading): grade A; not independent.
- 25 Dec 2026, Brice Dudout, second maintainer, assisted by Claude (PR #3817; a model review, no Arabist): counts recomputed (101 signs, 30 shapes); no approval and no grade.
- No person who reads Arabic has checked the reading.

## Remaining gaps

- two corrected words, المسحوق (f. 139r) and الناس (f. 142r) - blocker: no-key-material; slips of the scribe, corrected and marked; both stand in letters in Or 3631
- the last letter of the first word on f. 76v (القرظ, القرص or القرض) - blocker: too-short; one place, and the other copies disagree
- the joined sign K in the name of the shrub (f. 141v) - blocker: too-short; it occurs once; the printed text gives the word as al-kakanj (winter cherry)

## Escalation

- [x] siblings: Or 3631 has all the words in letters, Add MS 18866 those of f. 76v
- [x] clear-pages: the whole volume looked at; no key page
- [x] known-keys: abjad digits explain half of the signs; Arabe 1224 and 2698 do not match
- [x] print: the edition of 2009 searched; Lutful-Huq 1955 not seen
- [x] key-rebuild: every sign but one has a value
- [x] retry: all signs copied again from the full-size images on 24 Dec 2026

## Files

`words.tsv` (one row per word), `signs.tsv` (shapes and letters), `build.py` (writes `transcription.txt`, `decryption.txt`, `key.tsv`, `validation.tsv`, `counts.txt`), `reading.md`, `translation.md`, `replay.py`.
