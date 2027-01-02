# A passage in numbers in Bercsényi's letter to Károlyi, Ungvár, 14 November 1710 (MNL OL P 396, series 1, no. 9250)

Status: decoded, not read (2 Jan 2027). A probable reading: 1 of 3 cipher words with nothing corrected (33.3%), strict count; all 22 numbers have a value. Key recovered from the ciphertext. Key state: recovered as far as the text shows it.

Contributed by Gábor Gyurák, https://doi.org/10.5281/zenodo.25902346 (CC BY 4.0), [issue #6207](https://github.com/dbourdeau/cyphersolver/issues/6207). Page: [karolyi1705](https://cyphersolver.com/karolyi1705.html), with the other texts of the same archive.

## The text

National Archives of Hungary, MNL OL, P 396 (Károlyi family), series 1, no. 9250, written at Ungvár at 4 p.m. The image is on eleveltar.hu (`HU_MNL_OL_W_287_P_396_1_09250_1`), which answers only connections from Hungary. We did not see it. It may not be shown without the archive's permission.

One passage of 22 numbers; the words before it are in clear.

```
131 1?2 113 181# 193 115~ 161# 155 188# 199# 154 189# 112 122# 141# 199 111 116# 118 187# 191 116
c   h   a   r    i   t    p    e   r    s    e   r    a   l    n    i   a   k    a   r    i   a
```

(# underlined, ~ curved mark above, ? blotted digit)

> (hogy az ellenség) C[h]arí[r]t perse[qu]álni akarja.

> (that the enemy) wants to pursue Charír.

Charír, or Sarier, is the contributor's identification: a commander in Rákóczi's army whom Bercsényi names in the same letter.

## The key

Every number begins with 1. The middle digit gives the letter; the last digit has no meaning. Plain numbers are a to i, underlined ones k to s, numbers with a curved mark t to z, in an alphabet of 24 letters. The same three groups stand in the archive's later list of keys for Rákóczi's letters (P 396 no. 11345), where the hundreds digit carries the letter. The contributor found that list afterwards. Above the numbers somebody had tried the first digit, which gives only a, k and t.

## Count, and why it is not called read

Three words. *akaria* comes whole from the key. *charit* has a blotted digit (h) and lacks the r of Charírt. *perseralni* has r (189, clear in the manuscript) where *persequálni* needs q (179) and has no u. So two of three words are corrected. Our rule for very short texts would allow two holes, but the evidence is too thin for that: 22 signs, one blotted, one that must be a slip. We hold it at "decoded, not read" until someone who knows the Hungarian of the time supports it. The contributor agrees with "probable".

## Earlier work

Kálmán Thaly printed the text without a solution (*Rákóczi Tár* II, Pest 1868, pp. 369-370). Benedek Láng's repertory (2015) is cited by the contributor. The contributor found no earlier solution and does not claim to be the first. Not seen by the contributor or by us: Zoltán Révay's books of 1974 and 1978. We did not see Thaly's print either.
Thaly adds that he tried several keys on it in vain, and that Károlyi had tried too.

## Transcription doubts

- `1?2` (the 2nd number) - read: 182, h; checked: image (by the contributor), decode; blotted, with two closed light spots one above the other, as in an 8. Thaly read 6, which gives f.
- `189#` (the 12th number) - read: r; checked: image (by the contributor), decode; clear, but q (179) is expected.
- `187#` (the 20th number) - read: r; checked: image (by the contributor), decode; Thaly prints 18.

We did not compare the transcription with the image.

## Verification

- `python docs/_replay.py bercsenyi1710 --check` reproduces, with the corrected letters marked.
- `docs/_validate.py` was not run: 22 signs are under its lower limit of 40.
- The contributor's `verify.py` was read, not run. Its score tests are the contributor's, and the contributor calls them weak evidence for so short a text.
- No person who knows the Hungarian of the time has checked the reading, as far as we know. We have not seen no. 11345.

## Remaining gaps

- *charit* and *perseralni* - blocker: too-short; each needs a correction that only the sense supports.

## Escalation

- [x] siblings: nos. 378, 379 and 699 have keys of their own
- [n/a] clear-pages: no clear copy is known
- [x] known-keys: key list no. 11345 has the same three groups, with another digit for the letter (by the contributor)
- [x] print: Thaly 1868 prints the numbers unsolved (by the contributor)
- [x] key-rebuild: the rule gives every number a letter
- [x] retry: the contributor looked at the blotted digit again after the review
