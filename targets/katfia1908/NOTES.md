# A telegram on the Katfia rebels, Khartoum to Cairo, 26 September 1908

Status: no write-up (a clear copy of the time lies in the file; a line stands on the page of [sudan1914](../sudan1914/NOTES.md), which has the same kind of key). Class: **already solved**: a copy in clear lies in the same file. New here: the cipher is solved from its letters alone, its keyword is FLAMINGO, and it corrects that copy. 43 of 49 cipher words (87.8%) come out exactly, 38 (77.6%) without any word that has a doubtful letter.

Durham University Library, Abbas Hilmi II papers, HIL/64/214, telegram no. 1054, from Khartoum to *Mulki*, Cairo. The clear copy is signed *Kanuni*, Khartoum, and ends "Wire Wingate"; both names look like office addresses. The first half is in clear: a court has tried seven "Katfia rebels" and sentenced two to death. Then 47 groups of five letters follow:

> [Two] of these five being slaves will be [recommended] to mercy stop. [Court] will assemble again to consider recommendations in cases of [five] not [sentenced] to death, but will not recommend to mercy two sentenced to death stop. The two [sentenced] to death were also charged with Tugr murders

Words in [ ] are not given exactly by the key.

## What the cipher corrects

The clear copy (HIL/64/62) has "two of these *fies*" and "in cases of *fies*". The cipher has *zvjk* = *five*, and then *zvkj* = *fiev*, the same word with the last two letters changed over. The sense agrees: seven rebels less two sentenced to death leaves five. The clear copy also has "recommend to mercy *those* sentenced to death" where the cipher has *two*.

## The cipher

One letter for one letter, words run together and cut into fives. The alphabet comes from a word, as in the telegram of 26 February 1914 ([sudan1914](../sudan1914/NOTES.md), WINDSOR): write FLAMINGO, then the unused letters in order, with I and J as one, and fold the row in half.

    F L A M I N G O B C D E H
    Z Y X W V U T S R Q P K

Each letter stands for the one above or below it; H stands for itself. See [key.tsv](key.tsv). The first letter of the message (f) is probably a null. The last (r = b) is probably the start of *but*, the next word of the clear copy.

It is a different alphabet from that of the telegrams of November 1908 to January 1909 ([sirdar1909](../sirdar1909/NOTES.md)). Brice Dudout's test of that key failed partly because this telegram was among the test texts; he noted there that it must be in another alphabet.

## How it was solved

1. **Without any idea of the alphabet.** [solve.py](solve.py) reads only [transcription.txt](transcription.txt) and tries one-to-one alphabets by annealing against the repository's English letter model. The best scores -2.50 per letter and is reached from 8 of 16 starts; the same letters shuffled reach -3.98 at best ([solve.txt](solve.txt)). It gives 19 of the 24 letters as in key.tsv. The other five (a, d, f, i, j) occur three times or less.
2. **With the construction of 1914.** [word_key.py](word_key.py) makes an alphabet from each of 227,485 words of an English word list and scores it on the same cipher letters. FLAMINGO comes first with -2.57; the next word has -4.65 ([word_key.txt](word_key.txt)). It settles the five open letters.

That FLAMINGO makes this alphabet was found by us on 13 December 2026, from a table made with the clear copy, and is noted in sudan1914/source/KNOWN-STRUCTURE.tsv. The test here does not use that copy. We had known the clear copy since December. Neither script uses it, and the transcription was made by a reader who had seen neither key nor text.

## Transcription

- The blind reader saw only strips of the eleven cipher lines. Five counted words have a letter with more than one shape: *to* (twice, g or y), *again* (v or u), *were* (k, d or a, written over another letter), *charged* (q or g, f or t). In *sentenced* (25) the first letter of a group can be t or p.
- A checker copied the groups again without having seen the package: 230 of 235 letters agree, 233 with the alternatives given. In line 7 that copy has q where four others have a; enlarged, the letter has no tail, so a stays.
- Two blind copies by Brice Dudout's agents (27 November 2026, in sirdar1909/verification) and one of ours (12 December) agree with it nearly everywhere. They differ mainly in g or q and in b or l, which are hard to part in this hand.

## Words that are not exact

*gmo* (tws) for *two*: s and o changed over with the next word's first letter. *recmmmended*: o left out and one m too many. *gourt* for *court*. *fiev* for *five* the second time. *sentenced* twice with a letter a, once where q belongs and once where u belongs. All are clear on the scan, except the last letter of word 25.

## Transcription doubts

The review of 2 January 2027 did not open the image; the checks named here are the contributor's.


- g or y (*to*, words 10 and 42) - read: gs = to; checked: image, decode, transcription; y would give no word
- v or u (*again*, word 16) - read: xtxvu = again; checked: image, decode, transcription; the clear copy has the word
- k, d or a (*were*, word 44) - read: mkbk = were; checked: image, decode, transcription; written over another letter
- q or g, f or t (*charged*, word 46) - read: qhxbtkp = charged; checked: image, decode, transcription; the clear copy has the word
- t or p (first letter of a group in *sentenced*, word 25) - read: not counted; checked: image, decode, transcription
- a or q (line 7) - read: a; checked: image, decode, transcription; one copy has q, four have a; enlarged, the letter has no tail

## Remaining gaps

- The rest of the message: blocker: no-key-material. The sheet is full and has no signature, and the clear copy goes on, so a second cipher sheet must have existed. The Durham sweep did not find it in HIL/64 or 65.

The slips are in the telegram itself. They stay marked and uncounted.

## Prior art

- The writer of the clear copy, 1908.
- This repository's Durham sweep of November 2026 found the telegram and paired it with its clear copy. Brice Dudout transcribed both twice and showed that the later key does not fit (sirdar1909, pull request 1025).
- No earlier reading of the cipher was found in the repository (folders, issues, pull requests) or in our list of 11,608 Zenodo records on ciphers (to 2 January 2027; the DataCite index did not answer that day).

Independent AI check; no person has compared the letters with the scan. No image is included: Durham gives the scans under CC BY-NC-ND 4.0. They can be seen at the addresses in [sources.tsv](sources.tsv).
