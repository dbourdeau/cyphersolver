# Cipher postcard to Miss Powditch, Southwold, 2 September 1904

Status: read in part

Class since 1 Jan 2027: **read (at least 75% of the cipher words)**, by the thresholds of README Conventions; the counts are unchanged. Lines that cite the 95% bar are older.

Sid thanks Hilda for a postcard and asks her to send another. The card shows *The Grampians*, after S. J. Barnes. The picture alone does not locate Sid.

[Reading](reading.md) · [Address and cipher](https://api.hcportal.eu/media/4507/pc_hcp_163_adr.JPG) · [Picture](https://api.hcportal.eu/media/4506/pc_hcp_163_pic.JPG) · [HCPortal 1482, pc_hcp_163](https://crypto.hcportal.eu/dashboard/cryptograms/1482)

## Why Hilda fits

Tomáš Pavuk (JOPPA5) proposed *Dear Linda* and *Sid?* on 30 October 2026. His five values + d, x e, dash a, 2 r and ÷ i stand. The footed peak A occurs in *thanks* and *here*, so it reads h. The three-stroke zigzag W begins *like* and occurs in *would*, so it reads l. The second word A ÷ W + - then reads *Hilda*. The two-stroke V, labelled v, gives n in *thanks*, *send* and *soon*.

A later check of Suzie Morley’s [1901 census transcription for Southwold](https://debenham-ops.org.uk/g0/p210.htm#i6285) places siblings [Hilda Sophia Powditch](https://debenham-ops.org.uk/g0/p210.htm#i6288) and [Sidney Bardwell Powditch](https://debenham-ops.org.uk/g0/p210.htm#i6287) in William Powditch’s household at 50 Stradbroke Road. These census names are the main outside support for identifying Hilda and Sid as the correspondents. The handwriting and the identity of the villa remain unverified.

## Recovering the key

Turn the address side clockwise. The [first copy](first-copy.txt) records all seven rows and the low ticks. It predates consultation of Pavuk’s detailed notes, which were seen before fitting. *Sid* was already suggested and cannot serve as a new prediction.

The first four rows supplied the [table](key.json). Keeping one value for Z gave no consistent English word-pattern fit. The first reader split it during fitting. Two further copies distinguished both shapes from the strokes alone. Even without the disputed word in row 4, the fits beginning *Dear* retained *Hilda*, *send* and *Sid*. Other fits can begin *year*. This does not establish a unique key.

The initial transfer to rows 5–7 gave *place*, *send* and *Sid*, with an extra dash and several uncertain signs in between. This was a local comparison without a public freeze. A separate reader copied all seven rows without seeing the proposed text. Comparison on the larger scan resolves the dash and gives *soon* using the earlier values.

The [collated transcription](transcription.txt) and [literal decryption](decryption.txt) match by row. P.C. counts as one word each time, including across rows 5 and 6. The strict count is 21 of 24 words. All 80 signs enter the validation file. The message is **too short** for statistical validation. The unvalued peak leaves 79 letters split into two runs. The validator scores 73 four-letter sequences and requires 80. The test neither supports nor rejects the reading.

## Transcription doubts

- Z (rows 1–3 and 6) - read: Zf = k, Zr = o; checked: image, decode, transcription; the foot is flat in thanks and like, rising in for, you, would, to, soon and lose.
- W and T (rows 1–4) - read: l and y; checked: image, decode, transcription; the rising stroke overshoots the low junction in you and pretty. The unextended zigzag in Hilda recurs in like.
- Bj and W + (row 2) - read: w and ld in would; checked: image, decode, transcription; Bj has a diagonal off the double bar of B. The final zigzag and cross overlap the printed notice. The smaller copy is ambiguous there.
- N, 7 and ticks (rows 3–4) - read: t in to and it; checked: image, decode, transcription; the left end of the bar varies. Small low ticks cross the watermark. Word boundaries in be here and lose are editorial.
- 1 7 o A (row 4) - read: stch on the chosen copy; checked: image, decode, transcription; the second sign has one bar. An alternative copy gives bi?ch. The fitting hypothesis r B o A is excluded from the literal text.
- 2 and the two 7s (row 4) - read: r and tt in pretty; checked: image, decode, transcription; the curl over the watermark looks like an 8. The first copy left the second t open. The faint second slant lies under the printed notice, and this identification depends in part on context.
- Bare peak and dash (row 5) - read: ?e a P; checked: image, decode, transcription; the peak lacks the foot of A. The printed frame crosses one long pencil dash.
- 9, M and hook (row 6) - read: r Zr Zr v and W Zr r x; checked: image, decode, transcription; a printed P overlaps the first hook. The final sign of soon has two strokes. Both copies give the s hook in lose.

## Remaining gaps

- [such] in row 4 - blocker: needs-physical-access. An unobscured image could separate the first two strokes from the watermark.
- [m]e in row 5 - blocker: too-short. The bare peak occurs once and has no secure value.
- Lo[v]e in row 6 - blocker: no-key-material. There is no clear example of v to tell a writer’s slip from a near-identical sign.

## Escalation

- [x] siblings - Searches by recipient, place and card ID found no related key. Pavuk also checked neighbouring HCP records 1479–1488. The card is a single item.
- [x] clear-pages - The picture, caption and address give no parallel text.
- [n/a] known-keys - No written key is linked in the public catalogue. DECODE was not checked because it requires login.
- [x] print - See [Prior art](PRIOR_ART.md) for the searches by name and phrase. The census was checked after the reading.
- [x] key-rebuild - Tested one Z against two, and omitted the doubtful word from the word-pattern fit. The other words already supply s, u, c and h.
- [x] retry - Compared copies against both scans. The 1785-pixel version helped with the lower rows but still carries the watermark.

## AI disclosure

OpenAI GPT-6.3 Astra made the first copy and reconstructed the table. Anthropic Claude Opus 5.5 checked the first four rows blind. After seeing the rest, that reviewer compared a separate blind copy by another Claude reader with the larger scan. OpenAI Codex prepared and tested these files. No human sign check is claimed.

Run `python targets/powditch1904/replay.py` to verify the derivatives and counts, then `python docs/_replay.py powditch1904 --check` and `python docs/_validate.py powditch1904` from the repository root.
