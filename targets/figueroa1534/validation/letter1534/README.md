# AGS EST,LEG,1367,56-57 (2 July 1534): how the reading was checked

Order of work, 22 Dec 2026. Transcription A and `key_own.tsv` were made from the image, then frozen with `PREREG.md`
(in French, SHA-256 in `SHA256SUMS`) before Tomokiyo's key image or the text of issue #2194 was opened. We knew that
both existed, that Tomokiyo had used this letter for his key, and that the cipher was a simple substitution.

- `decode.py`: key applied to transcription A, and A against the blind transcription B (a separate Claude sub-agent, shape
  labels supplied, no key, no reading): 182 of 183 signs agree. The one difference is under the cancelling stroke (L6, *Milan*).
- `shuffle.py`: 5,000 shuffled keys. A weak control, since the key was made on this text. The first run used a local
  copy of the word list; its output is not filed here, only that of this script.
- `key_compare.tsv`: against the two earlier keys, opened after the freeze. 23 of our 25 letter signs are in both with the
  same value; HB (t) and F- (o), one occurrence each, are in neither. No value disagrees. The comparison with
  shimakaze-maker's key, made on another letter (6 Sep 1534), was not in the frozen protocol.

There is no held-out portion: the text is too short (183 signs).
