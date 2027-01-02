# Postcard in private signs from Sande bei Bergedorf to Lütjenburg, 22 February 1901 (HCPortal 897 and 1181)

Status: read (2 Jan 2027). 40 of 41 cipher words (97.6%), strict count; all 201 signs have a value. Key recovered from the ciphertext alone. Key state: recovered (22 signs).

Contributed by Bryce Adams, https://bryce.se, [issue #6157](https://github.com/dbourdeau/cyphersolver/issues/6157) (text CC BY 4.0, script MIT), with AI tools. Not in our catalogue.

## The card

Picture postcard, four lines of signs on the picture side, in the postcard collection of Tobias Schrödel. "Sande bei Bergedorf" is printed on the card and the date "22.2.01." is written in clear. Postmark: Bergedorf, 23 February 1901. C. writes to Fräulein D. J. in Lütjenburg (East Holstein). Both are private people: we use initials in our own text. The page gives the names inside the message by initials, and so do `decryption.txt`, `reading.txt` and `translation.txt`. The sign transcription is complete, so the key still gives the three names; their letters stand also in `replay.py` and `validation.tsv`, which need them for the tests.

The portal has the same card twice, scanned twice:

- [HCPortal 897](https://crypto.hcportal.eu/dashboard/cryptograms/897) (media 2751, picture side; 2752, address side)
- [HCPortal 1181](https://crypto.hcportal.eu/dashboard/cryptograms/1181) (media 3603, picture side)

Both records said "Not solved" on 2 January 2027. The images are linked, not copied: the terms of the portal do not allow copies on another server.

## The cipher

One sign for one letter, with spaces between the words and full stops. 22 signs in the table: ch has a sign of its own, and ü is the sign for u with two dots. j, p, q, x, y, ä, ö and ß do not occur as cipher.

**The tall slash is both d and s.** It stands for d in nine places and for s in five: *wirst*, *günstige*, *Sonntag*, *Es*, *so*. The key cannot tell which; the sense decides. In `decryption.txt` it is always d.

`key.tsv` is the table with the number of uses, `transcription.txt` the signs, `decryption.txt` the output of the key (names by initials), `reading.txt` and `translation.txt` the text and the English.

## How the key was found

From the ciphertext alone, by the contributor's account: word patterns and a German letter model. There is no outside plaintext for the card.

## Earlier work

- Tomáš Pavuk's `hcsolve` has a folder for this card (`hcp-897`, 3 November 2026): tried, nothing read.
- HCPortal's register of AI decipherments had no entry for it when the review looked (2 January 2027).
- Our own hunt of December 2026 listed it as unread (`research/hunt_2026-12-21/hcportal/held.json`), with the note that 1181 is the same card.
- We found no earlier reading. Tobias Schrödel's books were not checked.

## Transcription doubts

- `n a ch m t t a g` (L1, word 8) - read: `Nachm[i]ttag`; checked: image, decode; a small fleck of ink stands between m and tt and may be a crowded i. The contributor did not transcribe it. The i is supplied, so the word is a hole.
- `ds_sl` in *wirst*, *günstige*, *Sonntag*, *Es*, *so* - read: s; checked: image, decode; the same slash as for d.
- `v_ql` (*von*) and `c_gam` (the signature) stand once each - read: v, c; checked: image, decode; only these two words support them.

An AI agent for the maintainers compared all four lines with the full-size scan of record 897, sign by sign, knowing the text, and found no difference. No person has done so.

## Verification

- `python docs/_replay.py bergedorf1901 --check` reproduces: 35 words exact, 5 more with s for the slash, 1 with a supplied letter.
- The signs were counted again from the list: 201, as the contributor says. Five counts in the key table of the issue are wrong by one to three (a 12, e 33, i 16, r 18, t 17); `key.tsv` has the right ones.
- `docs/_validate.py bergedorf1901` (our test, model de-modern): pass. The key scores -2.24 per letter; 200 random keys reach -5.68 at best, and keys fitted to shuffled text -4.15 at best.
- The contributor's script was read, not run. Its random-key tests and the hash of the first transcription are not checked; that file was not sent.

## Remaining gaps

- L1 word 8, the i of *Nachmittag* - blocker: illegible; a fleck of ink on the card.

## Escalation

- [x] siblings: HCPortal 1181 is the same card; no other card in these signs is known to us
- [n/a] clear-pages: one card, no clear copy
- [n/a] known-keys: the key came from the card itself
- [x] print: hcsolve, the HCPortal register and our own lists searched; Schrödel's books not seen
- [x] key-rebuild: every sign has a value
- [x] retry: the one open place was looked at again on the full-size scan
