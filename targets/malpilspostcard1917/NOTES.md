# Latvian cipher postcard to Lemburg (Mālpils), Livonia, June 1917

Status: read in part

A soldier teases a young woman in Livonia: you Latvian maidens are in such a hurry to taste love, it seems with the Russian lads (that word is torn). An earlier reader had already written plain letters in pencil over much of the cipher. The [Latvian reading](reading.txt) gives 14 of the 19 cipher words (73.7%) straight from the key, just under the 75% bar. See the [literal decryption](decryption.txt), the [translation](translation.md) and [prior work](PRIOR_ART.md).

> Sv[ei]ka tauteet!!!
> Ak, Jūs latvju zeltenes!
> Un tik asi, asi veen steidzatees ar kree[vi]nee[m] izbaudit [...] mīlibu.
> [...]tle strēln[ee]ks

In modern spelling: *Sveika, tautiet! Ak, jūs latvju zeltenes! Un tik aši, aši vien steidzaties ar krieviņiem izbaudīt [...] mīlību. [...] strēlnieks.*

## The card

Šiauliai Aušros Museum, inventory F20-AP3-B2-L321, in the file "archive (photographs)" of the Lutheran church of Alkiškiai. The museum describes the back as "ciphered (?) or corrected text in Latvian". The address, in Russian, is to the Lemburg post office, Livonia, Rembate parish, to a Miss E. (*М-elle E.*); the surname is faded. The postmark is dated 8 June 1917, presumably Old Style (21 June New Style), and seems to begin ПОЛЕ..., that is, a field post office. This fits the last word, *strēlnieks*, rifleman.

The message is in purple ink. Over many letters someone has written other letters in grey-green pencil.

## The cipher

Four pairs of letters change places: **a-g, d-e, i-r, l-o**. Every other letter stays as it is, and the words are divided. The ending *-ie-* is written *ee*, as in the older Latvian spelling. The stroke for a long vowel stays over its letter (*Jūs*, and *mīlibu*, where it stands over the cipher r).

The writer seems to have forgotten the cipher several times and put it right. In *asi, asi* there is a plain i with a small mark above it, which we take as the cipher letter r; the same happens at the start of *izbaudit*.

## How it was read

1. The pencil letters are an earlier reader's decipherment. They give a value for every changed letter that occurs: a for g, e for d, l for o, d for e, i for r and r for i. With the unchanged letters they give seven of our 14 words outright: *tauteet, ak, latvju, zeltenes, veen, steidzatees, ar*, and most of *izbaudit*. They were in view from the start, so this is not a solution from the ciphertext alone. New here are the key as a rule, the words that the pencil does not give, and the sense of the whole.
2. The key was written down and hashed before any outside source was opened ([work/freeze.md](work/freeze.md)).
3. `derive_key.py` then searched on the ink alone, without the pencil letters. Over all words without a torn letter, doubtful ones included, the best set of letter swaps is these four pairs. An independent search on another copy and only 13 words fixed a-g, d-e and l-o but not i-r. That pair rests on *mīlibu, ar, izbaudit* and *steidzatees*, some of them doubtful, and on the pencil. The score of the key is -2.155 per letter. The best of 20 shuffled texts reaches -3.470. Among all 51,975 sets of four swaps in the twelve likeliest letters, this key ranks first.

The pencil agrees with the key in every place but one: over *trk* the reader wrote e (*tek*), where the key gives *tik* ([work/pencil.tsv](work/pencil.tsv)).

## Checks

- **Two copies.** The second copyist had only the images and was told that the text is not ordinary language. The differences are in [work/readers.tsv](work/readers.tsv). A third copy, made for an independent check, has the same letters as ours in nine of the 14 words counted; it differs in *asi* (twice), *steidzatees, ar* and *izbaudit*.
- **Image alone.** 6 of 19 words (31.6%) are the same in both copies by first choice: *tauteet, Jūs, latvju, zeltenes, ar, mīlibu*. Without *ar*, 5 are the same in all three copies. In the other eight words counted, a sign was settled by the sentence or by the writer's own habits, from shapes that the second copyist also allowed, with two exceptions, listed next.
- **An extra stroke in *tik*.** Two separate strokes stand between t and k. The second copyist allowed for one more letter there, so the word is not in the image-alone count.
- **Two places where the second copyist did not list our shape.** In *asi* they put the small r between s and i, not over the i. The mark could also be the hook of *š*, which would give the modern *aši*. Then the i was left unchanged by mistake, the key would give *ašr*, and both words would be lost: 12 of 19 (63.2%), still read in part. We read r because in both places the mark stands over the i and not over the s. In *izbaudit* they saw the z as a long stroke, f, j or long s; the same long stroke stands for z in *steidzatees*.
- Independent AI check; no person has compared the readings with the scan, and no Latvian speaker has read the text.

## Words not counted

| Word | What the card has |
|---|---|
| Sv[ei]ka | *Svrikg*, which the key turns into *Svirka*. The sign for e is missing and the next two do not fit *ei* under the key. The pencil reader also added an e |
| kree[vi]nee[m] | the paper is torn after *kree*; only the dot of the next-to-last lost sign is left, and the ending at the edge of the line is a small stroke. *Ar krieviņiem*, "with the Russian lads", fits |
| [...] | one sign before *mīlibu*, like d, which would be e. Its top runs into a grey smudge |
| [...]tle | a large capital, or two, then a tear, then t, o, d. It may be two words |
| strēln[ee]ks | two pale signs between n and k, which do not show the expected d d. *Strēlneeks* is the only dictionary word that fits |

## Transcription doubts

The review of 2 January 2027 did not open the image; the checks named here are the contributor's.


- t r k (line 3) - read: tik; checked: image, decode, transcription; two strokes stand between t and k, perhaps one letter more
- g s r (line 3, twice) - read: asi; checked: image, decode, transcription; a small mark over a plain i, taken as the cipher letter r; it could be the hook of š
- v d d n (line 3) - read: veen; checked: image, decode, transcription; the second copy has i n for the last letter and allows n
- r e z (line 4, stdrezgtdds) - read: idz (*steidzatees*); checked: image, decode, transcription; the second copy has r d and allows our shapes
- g k (line 2) - read: ak; checked: image, decode, transcription; the second copy has y and allows g; the pencil has a
- r z (line 5, rzbguert) - read: iz; checked: image, decode, transcription; the second copy saw the z as a long stroke; the same stroke is z in line 4
- s v r i k g (line 1) - read: Sv[ei]ka; checked: image, decode, transcription; the sign for e is missing and the next two do not fit
- ? ? (line 6, between n and k) - read: [ee]; checked: image, decode, transcription; two pale signs that do not show d d

## Remaining gaps

- The five words above - blocker: needs-physical-access. The museum's largest public scan (2577 by 1627 pixels) was used. The torn paper is lost; the two pale signs, the sign under the smudge and the ends of two strokes below the last line might show under another light.

## Escalation

- [x] siblings - Europeana searches for the place, the parish and cards in Latvian: no second card described as ciphered.
- [x] clear-pages - The address side is in clear and has no message. The other side is a printed picture.
- [x] known-keys - The key is the four pairs; the pencil letters agree with it.
- [x] print - No printed or posted reading found (PRIOR_ART.md).
- [x] key-rebuild - The key is a rule of four pairs; the other letters stay as they are.
- [x] retry - The doubtful letters were copied again by a second and a third AI reader (see Transcription doubts); five words stay open.
