# JRL B 5652 · catalogue 3860

Status: attempted, open. No key or cipher reading obtained.

## Document and sources

John Rylands Library, Genizah B 5652, one leaf with writing in two orientations.
PGP 32630 describes a Judaeo-Arabic family letter with a waṣiyya, an urgent
request and greetings. The Manchester catalogue associates the leaf with the
cipher family published by Gideon Bohak.

Images are University of Manchester, CC BY-NC-SA 4.0, and were retrieved from the
open IIIF service. No reproduction order or separate image agreement was involved.
Large images and generated crops are kept out of git.

- [Recto, native resolution](https://luna.manchester.ac.uk/luna/servlet/iiif/ManchesterDev~95~2~57816~106598/full/5350,/0/default.jpg), SHA-256 `515ef5ba86329c91346139d6da6dafafe868c448ffe35a1e2712dbf7ec2f8f95`
- [Verso, native resolution](https://luna.manchester.ac.uk/luna/servlet/iiif/ManchesterDev~95~2~57820~106599/full/5350,/0/default.jpg), SHA-256 `4f6d04b7fd9c25b89d646287917e774ec9df00f0beba454d28534a9019683ea2`
- [PGP 32630](https://geniza.princeton.edu/en/documents/32630/)
- [PGP IIIF manifest](https://princetongenizalab.github.io/iiif/jrl/b/b-5652.json)

## Prior art and key

Gideon Bohak, “Cracking the Code and Finding the Gold: A Dream Request from the
Cairo Genizah” (2010), pp. 9–23, was read from the contributor-supplied PDF.
The article prints the complete deciphered K24.19 text and a 22-sign table in
fig. 3, p. 21. B 5652 is absent from the article. The earlier project vetting
also found no reading on PGP, DECODE, Tomokiyo's pages or in the literature it
searched; FGP, Schaefer-Shaked and Friedberg remain unchecked.

The table's dotted-circle, ring-ended, X, H and U forms have visual parallels on
B 5652. Exact token correspondences have not been established, and the table has
not been applied. The key state is therefore **none** for this attempt.

## Transcription and reading

`transcription.txt` is an orientation-separated partial working record. The
Hebrew anchor אשרי אדם מצא חכמה (Proverbs 3:13) is secure. Ordinary Judaeo-Arabic
material, including בהא ולא in the opposite orientation, is present. These are
clear-text anchors and are excluded from the cipher read share.

The smaller verso inscriptions, the recto main body and the recto foot are not
fully tokenised. Some apparent signs may be ordinary Hebrew-script writing. No
interlinear decipherment was seen. No cipher tokens give a claimed reading.

## Failed segmentation experiment

`segment_foot.py` reproduces the adaptive-background and connected-component
experiment on the recto foot:

```sh
python targets/b5652/segment_foot.py /path/to/b5652-1-large.jpg --output-dir /tmp/b5652-segmentation
```

It produced **146 disconnected components**, rather than a usable sequence of
signs, because broken strokes, dots and paper damage fragmented the writing. The
automatic boxes were abandoned. The overlay is a diagnostic output, not a
transcription, and is not committed.

## Transcription doubts

- Untranscribed signs (every span marked open in `transcription.txt`) - read: unresolved; checked: image; native recto, verso and rotated verso inspected, but token boundaries and identities remain open. No decode or independent transcription is available.
- Recto foot components (automatic experiment) - read: rejected as token boundaries; checked: image; the 146 boxes split individual signs and include damage, so they were not carried into the transcription.

## Method and extent

Method: **not solved**. Outcome: **not read**; key: **none**. The measured cipher
read share is 0: no cipher token was decoded. The secure clear-text words do not
count towards that figure. No reading was already published in the sources
checked.

## Remaining gaps

- Complete the sign-by-sign transcription of both orientations, distinguishing
  ordinary Hebrew letters from cipher signs - blocker: not-attempted (workable).
- Re-key Bohak's faint fig. 3 signs against K24.19's image and printed reading - blocker: not-attempted (workable).
- Apply the resulting key to the residual cipher candidates and assess the output - blocker: not-attempted (workable).
- Obtain an independent blind transcription and settle doubtful signs against
  unoverlaid native crops - blocker: not-attempted (workable).
- Courtesy recommended by the earlier project note: contact the Rylands Genizah
  curators and Bohak before publishing a future reading.
