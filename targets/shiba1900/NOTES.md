# shiba1900: two telegrams of the Japanese military attaché Shiba Gorō, Peking to Tokyo, 29 May and 4 June 1900

Status: read. 58 of 60 cipher words are sure (96.7%). 4 June: 22 of 22. 29 May: 36 of 38, read under the floor for short texts (fewer than 40 cipher words, 2 holes).

Contributed by Andrew Sabo (lessoteric), Sydney, issue #3531, 24 Dec 2026, with Claude. Table, reading and translation CC BY 4.0, code MIT (statement in the issue, 24 Dec 2026, 20:45 UTC). `decode.py` and `control.py` were written for this folder by the maintainers' AI agent.

## Documents

Politisches Archiv des Auswärtigen Amts (PAAA), RZ 201/18497. Two telegraph forms, shown and transcribed in George Lasry's WWI Cipher Repository:

- t1: [image 584](https://www.ww1ciphers.com/message/paaa-rz201-18497-img584), 29 May 1900, no. 116, addressed "Sambosocho Tokio" (the Chief of the General Staff), handed in by G. Shiba. 246 figures.
- t2: [image 600](https://www.ww1ciphers.com/message/paaa-rz201-18497-img600), 4 June 1900, no. 577. 122 figures.

On 24 Dec 2026 the repository marked both as not deciphered.

**The figures come from the transcripts of the WWI Cipher Repository.** The contributor has no terms of reuse from it and asked that its two pages be linked and credited. `ciphertext.tsv` holds the figures only, as pairs, because the reading cannot be checked without them. The headings, the spacing of the forms and the images are on the two pages and are not copied. Neither the contributor nor the review compared the figures with the images.

## The key

One pair of figures stands for one kana. The second figure (2 to 8) is the column, the first (0 to 9) the place in it. 60 ends the message. The spacing on the forms has no meaning.

The whole table follows one rule. Write the iroha without ヰ, オ and ヱ, and then ン. After each kana put its p-form (ハ row only) and then its voiced form. There is no separate ジ; the telegrams use ヂ. Write the 69 signs down columns of ten, from 02. `decode.py` builds the table from this rule, with no cell typed in, and writes `key.tsv`.

48 of the 69 cells occur in the telegrams. The other 21 come from the rule only.

## How it was found

From the two ciphertexts alone, by the contributor's account. A free substitution search with a small kana model gave no reading, but three runs agreed on シンカンノコウツウ. The rest was done by hand, from repeats such as ホクキン テンシン カン (one sign in places 3, 5, 7 and 9). The 48 values then turned out to follow the iroha rule. 47 agree with it; the exception is 67 (see Doubtful words).

## Checks

- A decoder written in the review from the rule alone gives exactly the kana posted, for both telegrams. `decode.py` gives them too.
- `control.py` (result in `control.txt`): mean log10 probability per kana under a 1-2-3-gram model of Fukuzawa's *Gakumon no Susume* in kana (106,940 kana, from `targets/motono1874`), a text that has nothing to do with these telegrams. The table scores -1.657. The best of 5,000 tables with the same 69 signs shuffled scores -2.714. The best of 5,000 tables with the same rule on a shuffled syllabary scores -2.667. The best of the 68 shifts of the table scores -2.820. The same rule in the order a-i-u-e-o scores -3.056.
- The content fits the dates by the contributor's account (stations on the line near Peking burned on 28 May 1900). Not checked here.
- No Japanese speaker has checked the reading or the translation.

## Transcription doubts

- none: the figures come from the transcripts of the WWI Cipher Repository by way of the issue. Neither the contributor nor this project saw the images, so no figure was marked as doubtful and none was checked. The pair 67 on image 584 is the one to look at first

## Doubtful words

- 67 (t1, in ゴ-67-イヘイ) - ユ by the rule; the sense wants 護衛兵 (guards), then spelt with ヱイ. The table has no ヱ, so 67 may stand for ヱ in the real table, or the clerk slipped. It occurs once
- トヲチ (t1) - taken as 当地, "this place"; the three values are sure from other words, the word is the least certain of the reading
- フヂ and ヲヲシ (t2) - taken as 不時 and 多シ; the kana are sure, the characters are the contributor's choice

## Remaining gaps

- the word ゴユイヘイ (t1), 1 word - blocker: no-key-material; pair 67 occurs once and no table of the time is known
- the word トヲチ (t1), 1 word - blocker: no-key-material; the kana stand, the sense is not certain; a clear copy would settle it

## Escalation

- [x] siblings - the two telegrams share the table and confirm each other; whether the volume holds more was not looked for
- [x] clear-pages - none on the two pages of the repository
- [x] known-keys - the Japanese Army kana tables of 1901-1904 (issues #58, #371, #374) are later and different tables, by the contributor's account
- [x] print - no reading found on the web (contributor, 24 Dec 2026). JACAR and the General Staff history of 1900 were not searched; the contributor is looking for a clear copy in JACAR
- [x] key-rebuild - the table is complete and regular
- [x] retry - every pair has a value

## Prior art

Not found on 24 Dec 2026 in this repository (catalogue, leads, results) or on the web for the shelfmark, the sender and the plain text (contributor). Nothing under Shiba in our copy of the HCPortal register (review). Not checked: JACAR, printed Japanese sources, Reddit. It is not claimed that the content was unknown.

## Files

`ciphertext.tsv`, `key.tsv`, `decode.py`, `decryption.txt` (unedited output), `reading_ja.md`, `translation_en.md`, `control.py`, `control.txt`, `profile.json`.
