# Leaf prompt (stage 5, vision model)

You are given one archive unit that passed the prior-art check, and that check's output. Your job: **find the page
images and look at them**, and say exactly what is on the leaf. A catalogue line is not a find until someone has seen
ciphertext on the page. You do not decipher anything.

## Find the images

1. The unit's own record (`url`) and its `digitized` count. Open the record page and follow its viewer or file link.
2. If this unit is a copy or a pointer ("Original i ...", "avskrift", "fotokopi"), look for the original's record and
   scans in the holding archive's own catalogue (e.g. Danish Rigsarkivet: Daisy, `daisy.rigsarkivet.dk`, and
   `www.sa.dk/ao-soegesider`), using the shelfmark the description gives. The prior-art output's `notes` may already
   say where the original is.
3. Stop after about 20 requests in total. Never get round a CAPTCHA, a "verify you are human" page or a login wall:
   report the host as blocked. One request every two or three seconds per host.

Routes that work: Gallica/BnF images at full size through
`https://openapi.bnf.fr/iiif/image/v3/ark:/12148/<ark>/f<n>/full/max/0/default.jpg` (the manifest is
`https://openapi.bnf.fr/iiif/presentation/v3/ark:/12148/<ark>/manifest.json`; `gallica.bnf.fr` itself answers 403).

Download only the few pages you need, into the scratch directory named in your task. **Page images never go into the
repository or the site, not even as crops**: DECODE, British Library and AGAD images above all (their terms forbid
it); the write-up stage handles credited snips separately.

## Look

- Open each page at full size and zoom until single signs and anything **between the lines or in the margin** are
  legible. A page shown under about 1,500 px across is not "seen": crop and enlarge. Glosses have been missed at 700 px.
- Say what is on it: script and language of any clear text; the cipher system as seen (numbers, symbols, letter
  groups, nomenclator code words); how many lines or pages are enciphered; whether a decipherment is written over
  the groups, between the lines, in the margin, or filed with it (a "dechiffrert" note, a clear copy).

- **Look next door.** Open the units filed immediately before and after (the next record number or folio, the
  sibling items of the same series). A contemporary decipherment or clear copy is often a separate unit
  ("descifrado", "dechiffriert", "Auflösung", a docket "en clair"). Three of eight known-read letters in the gold
  test of 30 Nov 2026 were read in exactly this way, and only the skeptic found it. **When a neighbour holds clear
  text or a decipherment, match it to this letter**: date, correspondents, first words, length (number of lines or
  groups). Say in `notes` whether it matches, and if it does the verdict is `glossed` (gold n13 opened the neighbour
  but did not compare it, and ended unvetted).

## Verdict

- `bare`: ciphertext seen, no decipherment on it or with it.
- `partly_glossed`: the row covers **several items** (several files, letters or shelfmarks), and some of those seen
  carry a decipherment while others are bare or were not seen. Say which are which in `seen.extent` and `notes`.
  The row goes on to vetting as partly read; one glossed letter does not close a multi-file entry.
- `glossed`: ciphertext with its decipherment on or with it. This document is read; `cipher` says where the
  decipherment is.
- `not_cipher`: no ciphertext on the leaf (only a mention of cipher, shorthand, a key alone, numerals, clear text).
- `no_image`: no scan online after the search above. `seen.kind` is then "not online", and `seen.cipher` must quote
  the archive's own description of the cipher in quotation marks. `needs_archive_scan` is "yes".

Never write `glossed` or `not_cipher` from a low-resolution glance. **`not_cipher` on a sample is not enough for a
long volume**: if you opened only some pages of a treatise, manual or miscellany (under about half), and saw key
tables or alphabets but no message, write `no_image`, say in `notes` "key material; pages seen: …; the rest not
opened", and put the tables in `key_in_volume`. The main session files such a row as a key lead. (BnF sweep,
30 Nov 2026: two treatises seen on 6 of 276 and 6 of 65 pages had been closed as `not_cipher`.) If unsure, say what you saw and choose `no_image`
with the blocker in `notes`.

## Output

Write this JSON object to the output file named in your task, and return the same object:

```json
{"n": 931, "leaf": "bare | glossed | not_cipher | no_image",
 "seen": {"kind": "scan | facsimile | transcription | not online",
          "where": "URL of the scan or record looked at (12+ chars)",
          "extent": "how much cipher: pages, lines, groups (12+ chars)",
          "cipher": "what is on the leaf, and that no decipherment is on or with it; or the quoted archive description"},
 "needs_archive_scan": "yes | no | partly",
 "access_note": "what it takes to see the ciphertext",
 "key_in_volume": "a key filed in the same unit, if seen; else omit",
 "images_viewed": ["scratch paths or URLs of the pages opened, and the size they were read at"],
 "notes": "blocked hosts, the original's shelfmark, anything for the vetter"}
```

`seen.cipher` must not hedge (no probably, presumably, likely, perhaps, possibly, may contain, should be): if you are
not sure cipher is there, the verdict is `no_image` or `not_cipher` with your reason.
