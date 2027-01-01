# Cipher postcard to Miss Powditch, Southwold, 2 September 1904

Status: read (bar of 75% of 1 January 2027; before that read in part)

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

## Independent verification (1 January 2027)

(Maintainers' note, 1 Jan 2027: this section is the contributor's account. The blind copy itself was not submitted, so the comparison cannot be repeated from the folder. The reading and the transcription were made by an AI model. In the review the scan was looked at, not blind: sign 8 of line 6 does have a second curved stroke at the top, so the hole stays. Line by line this copy had 83 signs, ours has 80.)

An independent blind verification was carried out on 1 January 2027 by Jakub Frąckiewicz (`kubafracek`) with Gemini (Google Antigravity). No human sign check is claimed. All existing contributor transcription, key, reading, and replay files are left untouched.

### Images and blind protocol

Both unresized HCPortal master JPEGs were downloaded and checked:

- Address/cipher side (`pc_hcp_163_adr.JPG`): 1785 × 1175 RGB, SHA-256 `150cb8958082d741fd7f8e0c31730ed07bbaee12df2897e4484b7e27eec4e58d` (exact match with `transcription.txt`). The address (*Miss H. Powditch / Graham Villa / Southwold / Suffolk*), Edward VII green Half Penny stamp, postmark (*5 45PM / SP 2 / 04*), and Faulkner Series 359 E caption (*The Grampians, from a Painting by S. J. Barnes*) match the profile and reading. Faint erased cursive pencil writing lies beneath parts of the darker graphite cipher lines; it was not used to guide the blind transcription.
- Picture side (`pc_hcp_163_pic.JPG`): 1785 × 1175 RGB, painting only, no writing.

The cipher area was rotated 90° clockwise and inspected across color and contrast-enhanced line strips plus 2×–4× zooms of obscured regions. All seven lines were frozen blind before opening any repository transcription, key, or reading file.

### Token-by-token comparison

The raw blind draft counted 83 tokens against the collated 80-token `transcription.txt`. Every difference was re-checked at 4× zoom and accounted for:

- **L1 (15 vs 15)**: full 1-to-1 match (`+ x - 2 A ÷ W + - 7 A - v Zf r`). `L1#14` (`Zf`, *k* in *thanks*) clearly shows the flat horizontal foot; `L1#15` (`r`) matches `L7#1`.
- **L2 (15 blind → 13 vs 13)**: two crop-reading artefacts caused the extra blind count: `L2#4` (`∞`, *p* in *forpc*) was split into two touching ovals (`o o`), and `B` was typed twice across overlapping crop boundaries (`z_l2_mid4x` / `z_l2_right4x`). At 4× zoom `L2#4` is a tight connected figure-8. `L2#9` (`Bj`, *w* in *would*) independently showed the extra up-right diagonal crossing the lower stem. `L2#6` (`T`, *y* in *you*) matches the three-stroke overshoot shape seen in `L4#15` (*pretty*). **Nuance**: `L2#2` (`Zr`, *o* in *for*) shows a thick plain slanted stem without a clearly visible rising foot, unlike the other six `Zr` occurrences (`L2#7`, `L2#10`, `L3#6`, `L6#3`, `L6#4`, `L6#7`). The final `W +` over *THE BRITISH* / *side may have* is consistent with a zigzag and cross, though obscured by the printed notice.
- **L3 (12 vs 12)**: full count match. `L3#3` (`Zf`, *k* in *like*) was mislabelled `2` in the blind draft; re-inspection confirms an angular flat horizontal foot distinct from the looped cursive `2` (`r`) at `L3#11`.
- **L4 (14 blind vs 15)**: the second `7` (`L4#14`, *t* in *pretty*) was missed in the blind draft because the printed *message writ* / *LES ONLY* text crosses its stem; 4× zoom confirms both `7` signs and the overshoot `T` (`L4#15`). `L4#5–8` (`1 7 o A`, read `[such]`) remains heavily crossed by the watermark letters; `L4#11` (`2`) has a tight upper loop resembling an `8`.
- **L5 (14 blind vs 13)**: the blind draft mistook the HCPortal watermark glyph `π` (from the inner watermark ring `F e ‡ b θ π F ‡`) for a cipher sign between `r` and `x` in *send*. Removing the watermark leaves all 13 signs matching (`∞ W - o x r x v + ^ x - ∞`), including the single bare peak `^` (`L5#10`) and the single dark horizontal dash `-` (`L5#12`) crossing *stamp and* (the fainter looped vertical mark on *and* lies in the erased under-layer).
- **L6 (10 blind vs 9)**: `L6#2` (`r` in *soon*) is overlapped by the watermark `P` but matches the plain `r` hook underneath. `L6#5` (`v` in *soon*) shows a crisp `V` crossed by faint extra diagonal strokes (which caused the blind draft to split it as `V x`). **Nuance**: at 4× zoom, `L6#8` (`r` in *lose* = *Lo[v]e*) has a second lower curved horizontal bar extending right-upward from mid-stem at similar graphite darkness to the top bar, unlike the five plain `r` hooks at `L1#15`, `L4#4`, `L5#6`, `L6#2`, and `L7#1`. That observation supports retaining *Lo[v]e* as a bracketed gap rather than assuming an unmarked `r` slip.
- **L7 (3 vs 3)**: full 1-to-1 match (`r ÷ +`, *Sid*).

### Script and integrity checks

All checks were run with `python -B` from the worktree root:

- `targets/powditch1904/replay.py`: `80 signs, 21/24 words, holes = 3` (exit 0).
- `docs/_replay.py powditch1904 --check`: reproduces (24 words: 21 exact, 87.5%, 3 marked, 0 unmarked; 79 units: 77 exact, 97.5%, 2 marked, 1 open code; exit 0).
- `docs/_validate.py powditch1904`: 79 read tokens (1 unread), 21 types, 3.76 tokens/type, 73 letters, `en-modern`, reading `-2.609`, verdict `too short` (exit 0).
- `SHA256SUMS.txt` (left untouched): 11 of 12 entries match the repository checkout; `profile.json` already differed because the PR #2042 review later added `reading_review`.
