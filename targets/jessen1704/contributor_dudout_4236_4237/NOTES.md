# Jessen, Cracow, 13 and 16 Aug 1704 (catalogue 4236 and 4237): transcription and application of the jessen1704 key

Status: read in part. Contributor: Brice Dudout (with Claude). Target updated: `jessen1704`.

Rigsarkivet, TKUA Polen B no. 27, image set 262319: 4236 = images 49100094-97 (letter of 13 Aug 1704), 4237 = images
49100113-15 (letter of 16 Aug 1704). Images fetched from api.rigsarkivet.dk (not republished here).

## Key and credit
The key is `key_jessen1704.tsv`, applied unedited. It was rebuilt by Viktor Kvant (issue #1609, with Google Gemini) from the
interlinear decipherments of the duplicate volume 261461, and widened and checked by Daniel Bourdeau (round 30). We made no
change to it. **Independence caveat:** the duplicates that gave the key are copies of these same despatches (13 and 16 Aug),
so for 4236 the key values are not independent of the text; this is NOT a blind test of the key on a new piece. It is a
direct reading with a published key.

## What each document is
- 4236: German letter with long cipher passages (about 940 groups on 49100095-97): Patkul, the Muscovite troops, the Czar,
  subsidies, the treaty with the Republic of Poland. Interlinear contemporary glosses exist only on 49100095 (partial, small
  hand); the rest has none on this witness. The glossed passages agree with the key decode (e.g. "den König in Pohlen mit
  Patkul", "mit den Moscowitischen Trouppen" gloss vs key output), but the glosses were not used to fix any value.
- 4237: almost entirely clear German (49100115 has only the code 1302 twice). The cipher is on 49100113 right and 49100114:
  the passage "hiebey ... solches selbst in Ziffern gesetzt ... von Wort zu Wort ... dictiret" (the 4936 enclosure) and
  the continuation. 49100113 left is a clear Latin page (other hand), not transcribed.

## Method
1. Two independent blind transcriptions (fresh agents, no key, no access to each other): `transcription_pass_A.txt`, `_B.txt`
   (clear text and glosses as they read it, approximate; only numeric groups and signs enter the analysis).
2. Arbitration: groups on which both agree are kept (1,096 positions); the 72 positions where they differ are holes (`?`),
   not decided on the image here. Agreement by page 0.86-0.98 (`scripts/cmp.py`).
3. PREREG: `prereg/transcription_consensus.txt` frozen and RFC 3161 timestamped (DigiCert, 9 Dec 2026 20:30:47 GMT, `.tsq` /
   `.tsr`) before the key was applied.
4. One measurement (`scripts/measure.py`, output in `measure_out.txt`). The metric was written after the timestamp and before
   the first run (the bar of the common rules, S >= 0.85, was kept): S = share of cipher groups with a key value.
   Result S = 0.943 (1,031 groups; per image 0.916-0.962). Added test: mean letter-bigram log-likelihood of the decoded text
   against a German reference built from the clear German of the same letters, versus 200 key shuffles (value permuted among
   codes): real -2.555, best witness -2.707, mean -2.869, z +4.9. S passes; the margin over the best witness is 0.15 per
   character, which is not the +0.30 of the common rule (different metric, not comparable). We read it as clearly
   non-random German, not as a strong independent confirmation, given the caveat above.
5. Reading: `decryption_4236_4237.txt` = key applied group by group, no edit (syllables separated by spaces, `[n]` = code
   with no value, `?` = transcribers disagree). Notation: values of the key are "sure" as decoded; nothing was marked
   probable or restored here.

## Result
About 88% of the cipher group positions give a value (972 of 1,103 incl. 72 disputed and 59 unvalued); below the 95% read bar.
**Read in part.** The decode is coherent German: Patkul's credit with the King of Poland, the Muscovite troops, the Czar,
subsidies, the treaty renewal with the Republic of Poland, Denmark, Sweden and France, "Project ... in Ziffern gesetzt".

## Remaining gaps
- 59 unvalued codes (e.g. 629, 654, 668, 876, 1083, 1127, 1167, 1172, 1213, 1218): open-codes (not searched in 261461).
- 72 disputed positions: the images were not rechecked here; the two readers disagree.
- 49100095 glosses: only partly legible; not transcribed systematically.
- 49100113 left (clear Latin page) and the clear German text: not compared line by line.
