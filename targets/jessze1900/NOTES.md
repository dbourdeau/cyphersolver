# A verse postcard to Mariska Jessze, Inaszó, circa 1900

Status: read

The writer dreams of snow-white flowers falling from trees. Every petal bears Mariska’s face. The closing calls the writer *egy merész gondolkozású*, “one of bold mind”. The tiny initials below the frame are unread. The [address](https://api.hcportal.eu/media/2812/cpc_--__Kop_HU___adr.jpg) gives the Inaszó mining settlement via Salgótarján. The date is a catalogue estimate.

[Hungarian reading](reading.md) · [English translation](translation.md) · [Picture side](https://api.hcportal.eu/media/2811/cpc_--__Kop_HU___pic.jpg) · [HCPortal 917, Tobias Schrödel collection](https://crypto.hcportal.eu/dashboard/cryptograms/917)

## How to read the signs

Turn the picture a quarter turn counterclockwise. The title is row 1. The [first copy](first-copy.txt) preserves spacing and slashes. The [collated transcription](transcription.txt) gives one token per sign. Its line labels match the [literal decryption](decryption.txt). The [key](key.json) includes each accented form as written. H and h retain their values. The crossed ring Q differs from the dark oval with a stem D. P is a roof on two legs, E a reversed 3, e a cursive loop and v a low cup.

The opening #4DP42 fits *Kedves*. In the title, the next word begins with 42z and repeats the accented 4 and the hash sign. The repeated pair *hófehér virágok* in row 3, followed by *illatosak, szépek*, helps fix the values in the intervening line. An unseeded Hungarian language fit on the first three rows also returned these base values with accents stripped and H and h pooled.

The same reader saw the whole card when copying it. Before the later image corrections, the table gave all but one sign in the last two rows, including *S minden virág szirmán ott van a te … képed* and the closing *?gy merész gondolkozású*. This was a local check without a public freeze. The whole-card test in the profile uses the collated text. On the strict count, 35 of 36 words read. The clear initials and address are outside the count. Two cursive words above the name are left unresolved.

## Transcription doubts

- 2 and z (rows 1, 2 and 5) - read: 42z, 1z and the sequence 2z in őszinte; checked: image, decode, transcription; the angular notch separates z from the looped 2. A second copy reversed the pair in őszinte.
- Raised strokes (rows 2–5) - read: á, é, ó, ő and ú; checked: image, decode, transcription; the stroke above the last 1 in e42z1e was missed on the first pass. The second copy and enlargement support e42z1'e, or leszál. The mark in fákról falls over the oval. The two strokes in őszinte and szerető are distinct.
- 3 and E (row 4) - read: szirmán and aranyos; checked: image, decode, transcription; the closed 3 has a short tail unlike 9. E turns back like the reversed 3 elsewhere in virág.
- Dark sign before 9y (row 5) - read: 4, giving egy; checked: image, decode, transcription; the first copies suggest 6 or D. Enlargement shows the two upper prongs of a blotted 4. D has one stem.
- Joined runs (rows 4 and 5) - read: drága szerető and merész gondolkozású; checked: image, decode, transcription; the reading supplies word breaks while retaining the two slashes around the endearments.

## Remaining gaps

- leszá[l]l in row 2 - blocker: too-short. The written form has one final l. The verb occurs once. The second l in the modern spelling counts as a supplied letter.
- Initials below the frame and words above the address, in clear - blocker: illegible. The small flourishes do not securely identify the sender. The cursive strokes above the name overlap.

## Escalation

- [x] siblings - Searches by recipient, place and portal identifier found no second card carrying this alphabet. This is a loose postcard with no adjacent volume.
- [x] clear-pages - The address and the initials give no parallel copy of the poem.
- [n/a] known-keys - The public record links no key. DECODE requires login and was not checked.
- [x] print - Searches of verse fragments and earlier postcard work are in [Prior art](PRIOR_ART.md).
- [x] key-rebuild - Compared the greeting and refrain table with a separate substitution fit. The continuation distinguishes v in virág and van from u in hullanak.
- [x] retry - Compared the two complete copies against the enlarged scan, including each doubtful accent and the blot.

## Credit and AI disclosure

Tomáš Pavuk (JOPPA5) had tried *Kedves* and suggested two possible fragments on 12 October 2026. The detailed attempt was consulted after the first table was set. OpenAI GPT-6.3 Astra made the first transcription and fit. Anthropic Claude Opus 5.5 made a separate transcription before seeing that copy and checked the proposed key. OpenAI Codex prepared and tested these files. No person is claimed to have checked the signs.

Second reader, 14 Dec 2026 (issue 2341): Brice Dudout, a maintainer, with Claude Opus 5.5 drafting, made a blind transcription of L3, L4 and the start of L5 from the public image and decoded it with the published key: all agree (4 = e, 4' = e-acute, 1' = a-acute, 9 = g, # = k, 2 = s, 2z = sz, 5 = t, 0 = o, 0' = o-acute, 0" = o-double-acute, e = l, E = r, 3 = i, P = v, D = d). Its remarks (szirman, the third sign a closed loop with no descender, 3 defensible; the blot before gy read as 4; first-pass misreads fixed after zoom) are already in "Transcription doubts". The accent of leszal was not checked. Credited as a verification, not as independent verification (a maintainer).

Run `python targets/jessze1900/replay.py` to check the derivatives and counts, then `python docs/_replay.py jessze1900 --check` and `python docs/_validate.py jessze1900` from the repository root.
