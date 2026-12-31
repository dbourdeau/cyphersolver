# George Lasry's readings compared with ours, cuatrocienegas1913 (30 December 2026)

His two readings on The WWI Cipher Repository, CEHM LXVIII-1.2.56.1 (27 Jan 1913, https://www.ww1ciphers.com/m/3458)
and LXVIII-1.2.75.1 (28 Feb 1913, https://www.ww1ciphers.com/m/3459), as copied in [ww1ciphers_lasry.md](ww1ciphers_lasry.md),
were compared with this target's transcription, key and word list (transcription.txt, key.tsv, words.tsv). They are later
readings: this project's hunt read both letters on 23 December 2026 (research/hunt_2026-12-23/mexico3/attach.json).
Replaces gonzalez1913/lasry_verification.md, which had compared them with nothing (they were filed under the wrong target).

The comparison was made by an AI agent (Claude), run by run, from his "Groups (cipher = reading)" lines. No person has checked it.

## Result

Every cipher word he reads is the word we read, in both letters. Nothing changes in the count: fraction_read stays
0.933 (56 of 60 cipher words).

| letter | his runs (his count) | cipher words of ours | same word | differences |
|---|---:|---:|---:|---|
| LXVIII-1.2.75.1 | 25 | 55 | 55 | spelling of one word; one number copied differently |
| LXVIII-1.2.56.1 | 6 | 5 | 5 | two numbers copied differently |

Where the two copies of the numbers differ, our number gives the letter that he restores in brackets:

| letter | word | his number (our key on it; his reading) | our number (our key) |
|---|---|---|---|
| LXVIII-1.2.56.1 | perseguir | 56 (i; "pe(r)se...") | 58 (r) |
| LXVIII-1.2.56.1 | bandoleros | 57 (no value; "d(o)leros") | 59 (o) |
| LXVIII-1.2.75.1 | puedo | 77 (i; "pued(o)") | 27 (o) |

Other points:

- 21 in exigir: he writes *exijir*, we give 21 = g (*exigir*); 21 occurs once, so the table cannot decide; both
  spellings were in use in 1913. Our "one i too many" (exigiir) is in his copy too (77 before 58).
- 84 (once): he reads *con*, as the hunt of 23 December did; it stays a hole here (no second occurrence).
- 45 (once): he reads *a*, as we do; it stays a hole.
- 61 in perseguir: he also has no value for it (*se[g]u[…]*).

His readings do not settle any of our four holes: each rests on the same single occurrence that we have.
