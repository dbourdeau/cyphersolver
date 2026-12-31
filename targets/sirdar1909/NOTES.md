# sirdar1909: the Sirdar, Khartoum, to Herbert, Cairo, 9 January 1909

Status: read, 10 of 10 cipher words (100%); 2 of 38 letters mended. Catalogue 2907.
Method: key recovered based on adjacent plaintext (cipher/clear pairs of the same office), tested on a pair it had not seen.

[Reading](reading.md) · [English](translation.md) · [key](key.tsv) · [pairs](key_evidence_pairs.tsv) · [check](decode.py)

## The document

Durham University Library, Abbas Hilmi II papers, HIL/64/400 (unit HIL/64/1-1011, frame 68 of 234, bottom right), an Egyptian State Telegraphs
received form: Khartoum to Herbert, Cairo, no. 408, 57 words, 9 January 1909, signed Sirdar. Clear English, then eight five-letter groups.
[Viewer](https://n2t.durham.ac.uk/ark:/32150/t2mks65hc530.html) · [IIIF manifest](https://iiif.durham.ac.uk/manifests/trifle/32150/t2/mk/s6/t2mks65hc530/manifest).
No image is included here.

## The key

- One cipher letter for each plain letter, written into the clear text and grouped in fives; v is a null at the start and end of a passage.
- n has two signs (q and g); g is also g. Otherwise one value per sign.
- Built only from the telegram of 30 November 1908, which survives in cipher-mixed form (HIL/64/239-240) and in clear (HIL/64/118-119):
  three passages, 83 letters.

## Evidence

- Held out: the telegram of 3 January 1909 (HIL/64/402 cipher, HIL/64/403 clear, "Miralia Ibrahim Ragi's wall") was not used to build the key.
  The key gives 22 of its 23 letters (`decode.py --check`).
- The target gives an English sentence of ten words that follows the clear part: the Sirdar asks Herbert for his remarks on the request.

## What was checked

- All eight groups read on a full-resolution region of the scan (31 December 2026). The last group is `bpdyv`.
- The key over the target and the pairs by script (`decode.py --check`).
- Not checked: the Wingate papers (Sudan Archive) for a clear copy. No person has checked the reading.

## Transcription doubts

- eyybp (group 4, letter 3) - read: y; checked: image, decode; the key wants x (r) for remarks.
- xdwrt (group 5, letter 4) - read: r; checked: image, decode; the key wants e (y) for you.

## Escalation

- [x] siblings: the pairs of 30 Nov 1908 and 3 Jan 1909 in the same unit.
- [x] key-rebuild: done.
- [ ] print: Sudan Archive (Wingate papers) not searched.

## Credit

William L. L. Williams V, with Claude. Scouting of the pairs also by Gemini (Google), checked on the images by Claude.
