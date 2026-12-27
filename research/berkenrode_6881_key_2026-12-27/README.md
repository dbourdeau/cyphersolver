# Berkenrode code, 1755-1756: more key values from NA 1.01.02 inv. 6881

This builds on Andrew Beling's (`ajbeling`) key for Berkenrode's code, `targets/berkenrode1755/key.tsv` in PR #4457. The notation, the nine series and the 380 values we start from are his. Nothing of that folder is changed here, and nothing here is a reading of the letter of 19 October 1755.

**Source.** Nationaal Archief, The Hague, 1.01.02 (States General) inv. 6881: secret letters of Lestevenon van Berkenrode from Paris, 1755-1757, bound with the clear copies made at the time. The scans are not in the repository.

**What was asked.** Do the numbers of these letters have the values of `key.tsv`? If so, what do their clear copies add?

## Result

| Letter | Scans (cipher; clear copy) | Rule | Groups tested | Agree with key.tsv | Best of 1,000 controls | Rule passed |
|---|---|---|---|---|---|---|
| 2 Oct 1755 | 237R; 238R | 1 | 41 | 33 (0.805) | 0.268 | yes |
| 27 July 1755 | 305R, 306L, 306R; 304R, 305L | 1 | 179 | 125 (0.698) | 0.173 | **no** (0.75 needed) |
| 24 July 1755 | 325R, 326L, 328R; 326R, 327L, 327R | 2 | 207 | 127 (0.614) | 0.184 | **no** (0.65 needed) |
| 18 Nov 1756 | 97R-100L; 100R-102L | 3 | 409 | 326 (0.797) | 0.196 | yes |
| 17 Oct 1756 | 104R, 105L, 107R, 108L; 105R, 106L, 106R | 3 | 234 | 195 (0.833) | 0.209 | yes |

A control is `key.tsv` with its values dealt out at random among its groups, scored in the same way.

- `additions.tsv`: **380 more values** (the same number as `key.tsv` by chance), from the three passing letters. None was in `key.tsv`. The last column gives, for each letter, how many of its places the program lines up with that very word; the rest are mostly inflected or compound forms (*ge-sloot-en*, *over-hel-de*), read by eye.
- Outside check: the additions alone, on the two July letters, which gave none of them: 61 of 74 agree on 24 July (0.824, best control 0.189) and 49 of 62 on 27 July (0.790, best control 0.194).
- 19 October 1755: 161 of its 409 groups have a value in `key.tsv` by our count (162 in PR #4457), 222 with the additions. The letter section (unmarked 1-240) stays without values, and the letter is not read here.
- `open.tsv`: what the copies suggest but the rules do not allow, with the reason.

## Three rules were written, not one

Read this before trusting the table.

1. Rule 1 (`concordance.py`) was hashed before any letter was transcribed. One letter passed, one failed.
2. The misses of 27 July were mostly groups used as syllables. Rule 2 (`concordance2.py`: struck-figure affixes left out, threshold 0.65) was hashed before 24 July was transcribed. 24 July failed it.
3. The search window of 25 words was too narrow, because passages spelled letter by letter shift the groups away from their words. Rule 3 (`concordance3.py`) is rule 2 with a window of 60. It was hashed before 18 November and 17 October 1756 were transcribed; both passed.

The two failures stand. The July letters gave no value. 2 October 1755 gives values because it passed rule 1; it is also 33 of 40 under rule 3. The July letters had been read before the additions were chosen, so the outside check is not blind, although no value was taken from them.

## How a value was taken

The rules V1-V3 are in the head of `concordance2.py`: one word or fixed phrase of the copy is left for the group, or the same group stands for the same word in several places; the value fits the alphabetical order of its series; the shape is not doubtful. A dash marks an inflected form, and the value given is the lemma. Many values rest on one place only (see the last column). The dotted (`d`) and struck (`s`) groups are names with no alphabetical order to check them.

## Second copy

A second agent copied the cipher and the clear text of the three passing letters from the images, without the key and without our copy (`second/`). Leaving aside groups that only one of us marked doubtful, the two cipher copies differ in a handful of places (n83/b83, v438/v458, n24/n44 twice, n64/n66, n21/n24, one blotted group kept or left out), and none of these carries a value of `additions.tsv`. Values resting only on a shape that either of us doubted were left out. Both copies were made by AI agents of the same kind, so shared mistakes are possible. The July letters were copied once.

## Points in key.tsv worth a second look

We changed nothing; each of these rests on one place.

- `b431` *onder*: on 18 Nov 1756 it stands in *onnoemelijke* (`b431 b264 s324`), and *onder* is `b671`. It may be another *on-*.
- `c838` *volstrekt*: on 18 Nov 1756 `c51 c838` stands for *ten volle*.
- `1352` *bij*: twice it stands where the copy has *in* or *beide*.

## Limits

Inv. 6881 also holds letters whose marks look different (no tilde, caron or struck figures, for example scans 219-222, 232-235, 271-274). They look like another code and were not tested. Other letters that seem to have the marks of this code and a clear copy were not transcribed, and not all were checked: scans 127-128, 164-165, 168, 172, 332-333, 337-338, 347-348, 359-363, 373, 378-381.

## Files

- `concordance.py`, `concordance2.py`, `concordance3.py`: the three rules, byte for byte as hashed.
- `check.py KEY OCT`: prints every count above from `key.tsv` and `1755oct_transcription.txt` of PR #4457. `support.py` made the last column of `additions.tsv`.
- `letters/`: cipher and clear text of the five letters, as hashed. `second/`: the second copies.
- `SHA256SUMS`: hashes. Our `research/README.md` index line is left to the next run of `research/_index.py`, which has many other folders to file. Times of freezing on 27 December 2026 (UTC, our own clock, no outside timestamp): rule 1 21:04; 2 October and 27 July 1755 21:06:04; rule 2 21:06:46; 24 July 21:08:05; rule 3 21:08:36; 18 November 21:11; 17 October 21:16; additions 21:23.
- Key used: `key.tsv` of PR #4457 at commit `4a6e18d9`, SHA-256 `8bec70cd1eee9fa90bc4fa84fc5f4f232e6dca3e379d4614a884fac5df95bd11`.

Prepared with Claude agents, for Brice Dudout.
