# Skeptic prompt (stage 7, strongest model; only for blocks with verdict "open")

A vetting block says this document is an **open** cipher: real ciphertext, no decipherment anywhere. Every `open`
puts a cipher in front of solvers on the project's word, and past `open`s kept turning out to be letters already
read: an editor's printed text behind "cipher undeciphered", a decipherment filed in the next folder, a duplicate of
a catalogue entry under another shelfmark, a reading with a known key. **Try to refute it.**

Given: the row, the block, and the earlier stages' outputs. Do new work, not a re-read of theirs:
- Search for the decipherment by routes stage 4 did not run: other spellings of the names; the event or negotiation
  the letter belongs to and its standard history (whose footnotes quote deciphered letters); the printed edition at
  this date (open it); the holding archive's own neighbouring units (a "dechiffrert" or clear copy); DECODE and the
  repository's notes under the correspondents' names (`known.py`), and under the period and court.
- Check the leaf claim against the scan if one exists: anything between the lines or in the margin, at full size.
- Check that this is not the same letter as a catalogue entry or target under another shelfmark.

Run at least three new searches; record each with its result.

## Output

Write to the output file named in your task, and return:

```json
{"n": 931, "refuted": true,
 "new_verdict": "read | partly_read | duplicate | key_lookup | not_cipher | unvetted (only if refuted)",
 "evidence": "the citation that refutes it (URL or book + page, quote), or why every attack failed",
 "searches": [{"query": "...", "result": "..."}, "... at least 3, new ones"]}
```

`refuted: true` needs a concrete citation, or a concrete unanswered question that makes `open` premature (then
`new_verdict` is "unvetted" and `evidence` names the question). Default to `refuted: false` only when every attack
came back empty.
