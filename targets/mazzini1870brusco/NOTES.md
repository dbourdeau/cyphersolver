# Giuseppe Mazzini to Vincenzo Brusco Onnis, [Genoa, May 1870] (not in the catalogue): key Dante, Purgatorio I 1-12; "act where you can"

Status: read in part. 16 of 19 cipher words come whole from the attested key (84%). Three groups are open: one lacks its line number, one has a wrong number, one has letters where numbers should stand. Only the autograph can settle them.

Class since 1 Jan 2027: **read (at least 75% of the cipher words)**, by the thresholds of README Conventions; the counts are unchanged. Lines that cite the 95% bar are older.

Contributed by warrofua (issue #3947; CC BY 4.0 by the statement in issues #3719 and #3726, 25 Dec 2026).

## What it is

A letter of the weeks after the first risings of spring 1870. The edition dates it to Genoa, May 1870. Nineteen groups are written in the verse cipher that Mazzini used with many friends.

## The key

Dante, Purgatorio I 1-12, as printed in the edition that Mazzini saw through the press (La Commedia illustrata da Ugo Foscolo, vol. 3, London, Rolandi, 1843, pp. 1-2). The key pages were seen in the review and agree. Line VII needs the older wording "morta poesia": with "poesi'" Missori and surger fail. Other old prints have it too.

The earlier key for Brusco Onnis (Inferno XX, `mazzini1864brusco`) does not read this letter.

| document | words whole / all | share | state |
|---|---|---|---|
| vmmmmcxcvi: VMMMMCXCVI, to Vincenzo Brusco Onnis, [Genoa, May 1870] (vol. LXXXIX p. 201) | 16/19 | 84.2% | read in part |

Two more names from the same issue, Nervi and Sturla in letters of April 1870 to Sara Nathan, are in `mazzini1861petrarca`, because they use that key.

## Checks

- All 19 groups compared with the page image of p. 201: no difference from the issue.
- The 12 key lines compared with the page images of the 1843 edition: they agree.
- `python control.py`: 16 of 16 whole words with the real key; 2000 shuffles inside the lines give at most 2 (mean 0.03).
- The search that found the key was not run again.
- No person has checked this reading.

## Transcription doubts

- none in the print: every group is clear on the page image. The manuscript was not seen; the signs are those of the edition.

## Remaining gaps

- vmmmmcxcvi.g03 `II.11.7.9.3.V.10.9.` ([inviso]) - blocker: needs-physical-access: the key gives cnvaso; invaso needs 10 for 11, inviso (the old explanation) needs 4 for 3 as well
- vmmmmcxcvi.g04 `20.27.4.21.8., etc.` ([nostr]) - blocker: needs-physical-access: no line number is printed; on the line before (V) it gives no word; line VI gives nostr, as in the old explanation. VI would carry on by itself if this group stood directly after dai
- vmmmmcxcvi.g07 `B.VIII.O.N.XI.I.` (#) - blocker: needs-physical-access: letters stand where numbers should be; warrofua suggests bande

## Escalation

- [x] siblings: no other letter with this key is known; Nervi and Sturla use the Petrarch key.
- [x] clear-pages: the old explanation covers six groups.
- [x] known-keys: Inferno XX and Petrarch do not read it.
- [x] print: only the national edition was seen.
- [x] key-rebuild: complete, a printed text.
- [x] retry: the three open groups tried on all twelve lines by the contributor.
- [ ] physical: the autograph in Rome not seen.

## Who

warrofua, with Anthropic Claude: key found, letter decoded and translated (issue #3947). Reviewed for the maintainers by an AI agent.
