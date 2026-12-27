# No 17: a comparison, not blind

This folder was set up as a blind test of a merged key on inv. 250 No 17 (`PROTOCOL.md`, left as it was written).
It is reported as a comparison that is **not blind**. While the cipher was being typed, a strip loaded to find the
page edge took in the first letters of about a dozen lines of the clerk's decipherment, at about one-seventh of full
size, before the second cipher page was typed. We cannot show that nothing passed from it into the typing. The
write-up, with the result and a timeline of what was seen, is the section "No 17" of
`targets/vanhaeften1798/vienna1808/NOTES.md` (`../NOTES.md` from here).

Files, in the order they were made:

- `PROTOCOL.md`, `make_key.py`, `key-stage2.tsv`, `score.py`: the design, the key and the scorer, committed before
  any scan of No 17 was opened.
- `no17-cipher.txt`: the cipher as typed, 453 groups, with the deviation in its header.
- `decode.py`, `no17-decoded.txt`: the cipher decoded with the key.
- `no17-decipher.txt`: the clerk's decipherment, typed by a separate subagent that was not given the cipher, the key
  or the decoding. Its last line is a correction to its heading, added after the scoring.
- `result.json`, `groups.tsv`: written by `score.py`, run once.

Made by Claude Code (Claude Opus 5.5) for Team CIARA; no person has checked it. CC BY 4.0.
