# Personal notice headed UOUIE TQIOEY.— in The Standard (London), 20 June 1891

Status: **read**. 45 of 54 cipher words (83.3%) come out exactly as printed, with three letters that can be c or e taken as e. 42 (77.8%) without those three words. Both counts include *mes——m*, which the writer cut short and whose full form is a guess; without it they are 44 (81.5%) and 41 (75.9%). The key was found from the ciphertext alone.

The notice stands in the personal column, p. 1, col. 2. It is in cipher throughout, with "&" in clear, five lines and 211 letters. The printer set it badly: nine words have a wrong, missing or unreadable letter.

> To the Spiney.—Why [d]on't you come & talk when you see me. I trust [t]o you (remember that) never [t]o make slig[h]test try at mes——m. I like you & want to be friends. I've utterly & completely forgotten [the] past. [..] this absurd advertising is a secret & I ca[n] do what [many] can't: keep a sec[r]et.

Letters in [ ] are supplied from the sense and are not in the print; [..] is not read. *mes——m* is printed so, with a long dash; probably *mesmerism*. *Spiney* is the name of the person addressed, as the key gives it. Its third letter could also be h and its fourth o.

## The cipher

Vowels stay, and every other letter moves on to the next letter of the alphabet: b is c, d is e, t is u. The consonants d, h, n and t therefore land on a vowel, and a printed e, i, o or u has two values (e or d, i or h, o or n, u or t). The word *I* is moved on too (j), also in *I've*, and u is moved on in *you* and *utterly* (v). y stays at the end of a word and moves on at its head (z). See [key.tsv](key.tsv).

    X i y   c o o u   z o v   d o n e   &   u a m l   x i e o   z o v   t e e   n e
    W h y  [d]o n't   y o u   c o m e   &   t a l k   w h e n   y o u   s e e   m e

Spaces are often missing in the print (*zovdone*, *zovteene*), so the cut into 54 words in [words.tsv](words.tsv) is ours. Because four letters have two values, the sense decides between them: with the first value alone, 29 of the 54 words are exact.

## How the key was found

[derive_key.py](derive_key.py) scores 75 rules with the repository's English letter model: every shift with all letters moved, every shift with the vowels left alone, and every shift in the reversed alphabet. "Vowels stay, the rest one on" scores -2.35 per letter; the next best rule scores -4.63. Random consonant keys with the same freedom reach -4.26 at best in 200 tries (mean -5.34, z 7.0).

## Words that are not exact

[slips.tsv](slips.tsv) has the list. Five look like slips in the copy or the setting: *coou* (eoou), *so* for *uo* twice, *tmihuetu* without the i for h, and *das* for *dao* (can). *me* stands for *uie* (the), *tedoeu* for *tedseu* (secret). *naux* gives *matw* or *mauw*; the sense wants *many* (naoy), which is two letters off. *Rm* is not read: the first letter is broken, and the sense wants *All*.

## Transcription doubts

- *zovte[e]ne*, *gsi[e]oet*, *a[e]wesuitioh* - read: e; checked: image, decode, transcription; the letter in [ ] can be c or e on the scan, and only e gives a word (*see*, *friends*, *advertising*). These are the three words left out of the count from the image alone.
- *Rm* - read: open; checked: image, decode, transcription; the first letter can be R, K, B or H.
- *Jdas eo* - read: I ca[n] do; checked: image, decode, transcription; there is a clear space before *eo*, so the words are not *I care*.

A second AI reader copied the notice without the key or the reading ([blind_copy.txt](blind_copy.txt)). The two copies agree letter for letter except at the first three places above, where the second has c, with e as the other possibility. It also lists the letters whose print is weak. At each of them the key gives a word with the letter as copied, except in *Rm*, *me*, *das* and *tedoeu*. The review of 2 January 2027 did not open the image.

## Remaining gaps

- *Rm*, *me*, *tedoeu* - blocker: needs-physical-access. A better copy of the page might settle them.
- *coou*, *so* (twice), *tmihuetu*, *das*, *naux* - blocker: no-key-material. They are clear on the page; the advertiser's own manuscript would show what was meant.

## Prior art

No earlier reading found in this repository (folders, issues and pull requests), in the list of cipher papers on Zenodo, or on the web on 2 January 2027. F. E. Hulme, *Cryptography* (1898), prints notices from *The Standard*, but not this one. Not compared: Jean Palmer (Tony Gaffney), *The Agony Column Codes & Ciphers* (2005), which prints many such notices and may have it, so no claim to be first is made.

## Checks

- `derive_key.py --check --control`, `decode.py --check`, `docs/_replay.py standard1891spiney --check` (45 exact, 6 marked, 3 without value).
- `docs/_validate.py` does not apply: the key is polyphonic.
- A further AI check made its own copy and solved the notice before it opened this folder: same key, same counts. It had already seen the two words of the heading solved.
- Independent AI check; no person has compared the readings with the scans.

## Source and licence

The scan is from Newspapers.com, image 409757709, seen with a subscription ([sources.tsv](sources.tsv) has the address and checksum). It is not copied here. The newspaper text of 1891 is out of copyright. The transcription, scripts and reading are contributed under CC BY 4.0.
