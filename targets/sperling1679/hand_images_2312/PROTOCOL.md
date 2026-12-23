# Protocol: key v4 on hand-taken images of R0003391 (written before any transcription)

Images: R0003391 images 134, 142, 152, 157, taken by hand by Brice Dudout on 23 Dec 2026 (SHA-256 in captures.sha256). Not in the repository.
Key: `key_sperling1679_v4.tsv` from origin/main, unchanged; for the measure `key_v4_folded.tsv`, the file frozen for PR #3011.

1. Scope: every numerical System 3 passage without gloss on these four images. Glossed passages are left out of the measure.
   A passage that turns out to repeat a letter already used for the key or read elsewhere is reported and left out of the measure.
2. Transcription A by the main agent (it has seen the key file, so it is not blind). Transcription B by a separate agent that gets
   only the images and no key. Both are hashed. Differences are settled on the image, before anything is decoded. The settled file is hashed.
   `?` = illegible, `|` = clear words between groups.
3. One measure on all passages together, with the `lex` metric of `tools/holdout/measure.py` (min_word 4, min_groups 2), 200 controls
   that shuffle the key values among the codes present, seed 20261223.
   Primary lexicon: `lexicon_v2.txt` = the list used in PR #3011 + 138 period spellings taken from the sure words of the six published readings.
   On the old held-out passage of PR #3011 it gives 0.3806 (0.3387 with the old list); this was computed before this protocol.
   Bar, same as PR #3011: score >= 0.35 and score >= best control + 0.20. Secondary, for information: the old list, and each dispatch alone.
4. Reading: key unchanged. Word grades: sure = the key's output is a Swedish word or name that fits, with no change;
   probable = a slip, a doubtful figure or an uncertain word; unresolved = the rest. Only sure words count.
   Codes without any gloss are listed, and the count is also given with their words as holes.
5. Any new code value comes after the measure, is marked as proposed, and is not counted as sure.
6. Per dispatch: "read" needs 95% sure words; otherwise "read in part".

Limits known in advance: the freeze is local only (nothing is pushed), both transcribers are AI models of the same family.
