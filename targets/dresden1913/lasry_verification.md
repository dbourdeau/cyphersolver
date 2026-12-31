# Verification of George Lasry's readings (30 December 2026)

George Lasry's list of 30 December 2026 gives this telegram, ww1ciphers.com/m/8354 (`ww1ciphers_lasry.md`): 8 of 8 groups
read; the four groups this target leaves open are his.

## What was checked

- His figures and VB numbers are ours (his page also reads word 3 as *cnipsedeld*). Key 720 gives the same VB numbers.
- **Key:** the Verkehrsbuch itself is not held here, so the four values cannot be read from the book.
- **Consistency within our corpus:** none of the four groups stands in another telegram of ours; no clear copy is known.
  All four fit the brackets of `reading.tsv` (63406 between two *Telegramm* phrases, 59323 under *Schiff*, 65882 between
  *unterstehen* and *unterstützen*); 28355 *1* does not fit our guess of an *ab-* word, which was only a guess.
- **His other readings:** a harvest of the VB message pages of ww1ciphers.com (30 December 2026, page API) found 28355 = *1*
  in 17 other decrypted messages (one reads *Telegramm (Nr.) 1 Meldung*), and the other three in none. Only afterwards was
  it seen that the site's robots.txt carries `Content-Signal: ai-input=no`, so it was first left uncounted and the harvest
  was deleted.
- **Counted, 31 Dec 2026.** George Lasry then gave written leave (email of 31 Dec 2026; ww1ciphers.com/terms#cyphersolver)
  to retrieve his pages by automated means to compare readings, and allowed this match. Fetched again for the check,
  28355 = *1* stands in 18 other decrypted VB messages, 12 of them contemporary decryptions (Room 40 and State Department copies, ids in `lasry_verification.tsv`); 28353 is *abgeliefert*, so our *ab-* guess for the place fell. It is counted as
  **consistency**: 5 of 8 groups (0.625).

| Group | VB | His value | Verdict |
|---|---|---|---|
| 1 oreptacuse | 63406 | habe Telegramm (Nr.) erhalten | plausible |
| 2 bycygeglip | 28355 | 1 | consistency (18 other messages, 12 contemporary; counted 31 Dec 2026) |
| 5 lixivasque | 59323 | alle Schiffe (welche) | plausible |
| 8 perimageux | 65882 | unterstellt | plausible |

Ours before 4 of 8, his claim 8 of 8, verified and counted 1: ours after 5 of 8 (0.625).
