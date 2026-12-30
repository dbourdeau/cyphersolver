# Verification of George Lasry's readings, alvarado1916 (30 December 2026)

Checked: telegram 5661 of 5 May 1916 (https://www.ww1ciphers.com/m/15279), his group-by-group reading, against transcription_5661.txt and keys/marte.json (Clave Marte, offsets 12 0 18 20 4).

How:
1. His 521 groups aligned with our 522: 506 the same, 15 differ or are open on one side, 2 of ours not in his.
2. A phase path (keyword phase constant except at a few changes, a cost per change) fitted to his letters on OUR groups. The best path has five one-step changes, at groups 245, 372, 393, 430 and 503 of our transcription; our own phase_search.py (17 Dec 2026, penalty 25) has its five at 245, 372, 393, 433 and 503. The change near 430/433 lies among the unread ?? and the 68 of f. 38-39 and moves no word.
3. A word of his counts as verified only if every letter is given by the key on our groups under that path.

| message | ours before | his claim | verified |
|---|---|---|---|
| 5661 | 59 of 96 (25 estimated gap words, all holes) | about 95 of 96 | 79 of 98 (measured): +19 of his words by key, +1 (organización) from our own groups where his differ |

Not verified: 15 words whose letters he corrects or restores (plausible: C(a)rlos, Pinei(r)o, u(n)ión, q(u)e, dí[a]s, act[it]ud, ho(s)til, don(d)e, asesi(na)ndo, [s]ido, (r)ecogidos, refer[i]das, a[l]arm(a), gru(p)o, f(e)licista); 5 rejected where his transcription differs and ours does not give his word (desde, hace, Czaqerepeque; guatemalteco, where our groups give a doubled e; his o(r)ganización, where ours give organización). His *[su]pe que* is not taken: our first group gives *sé que*, read before.

fraction_read: 0.6515 (86 of 132, estimated) -> 0.791 (106 of 134, measured). 5661 stays "read in part" (0.806); reading review B recorded. Files: reading_5661_lasry.md, decryption_5661_phase.txt, translation_5661_lasry.md, lasry_verification.tsv.
