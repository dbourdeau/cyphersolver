# Frozen test plan: Alessandro Sforza's key of 1 Aug 1452 (Cremona, Biblioteca Statale, ms. Albertoni 97, PDF p. 55 right, "MccccLij die primo augusti prope Quinzanum / Zifra novissima cum Illustri domino Alexandro Sfortia") on the cipher letter signed "Idem A. Sfortia" (Milan State Archives, Carteggio Visconteo-Sforzesco cart. 1597 no. 140, DECODE R5447)

Written 14 Dec 2026 by an AI agent (Claude Opus 5.5) BEFORE the letter was decoded with this key. Local only.

## Why this pair
The letter (21 cipher lines, "Post data ... data ut in litteris hora 18", signed "Idem A. Sfortia") is the only signed Alessandro Sforza cipher letter found in a sweep of 89 unread Milan cipher records (cart. 1597-1598) on 14 Dec. Albertoni 97 has two keys with him: this one (1 Aug 1452) and one of 26 Oct 1460 (PDF p. 127 right). This one was chosen before decoding on sign repertoire alone (its rows hold pz, v., pi with ring, t with bar, the lying 8, ll, ff, T, 3, 4, 6, 8, 9 that the letter shows). Upstream: R5447 is in no catalogue entry; Prabal Gupta's PR 494 tried family E1 (which listed R5447) and found no key.

## Material and readers
- Key labels read by the builder (`VALUES.tsv`): 25+25+5 alphabet signs, 10 word signs, 6 nulls, 29+30 vowel-consonant syllables, 34 names. Doubtful: the last three alphabet columns (read et, con, rum); syllable ox and the name Bononienses are outside the crops (not seen by readers).
- Two blind AI readers, F and G (separate agents, Claude Opus 5.5), each saw only label-free crops of the key's signs and the 21 lines in thirds, and named key and letter signs with one catalogue (`key_catalogue_F/G.tsv`, `letter_F/G.txt`, briefs `../blindF/BRIEF_F.md`, `../blindG/BRIEF_G.md`). Neither saw values or the other's work. The builder did not look at either transcription's content before this freeze beyond a check that their tokens are in their catalogues.

## Decoder, statistic, null: as in the cotta1453 test (`decode.py`, `measure2.py`, `score.py`), with two additions to `decode.py` fixed now: spans marked struck through by the reader are dropped, and catalogue entries "-" (positions not seen) are ignored.
Statistic: mean character-trigram log-probability per spelled letter (top 30,000 words of upstream lang/lexicons/it.json.gz); null: 1,000 keys permuting the spelled values among alphabet, word and syllable positions; p = share of shuffled keys at or above.

## Calibration (before the run, `calibration.txt`; plants of 330 letters from upstream sforza1598 R5521 reading)
Clean z 4.4 both; 15% damage p 0/200 both; 30% damage p 1/200 (F) and 17/200 (G).

## Pass mark (fixed now)
**PASS if p <= 0.05 in BOTH arms and p <= 0.01 in at least one.** Otherwise a registered MISS, reported first. One run: `python3 -I measure2.py it_lexicon_top30000.tsv 1000 VALUES.tsv key_catalogue_X.tsv letter_X.txt`, X = F, G, into `RESULT.txt`.
