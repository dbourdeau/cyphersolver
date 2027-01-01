# Daniel O'Neill to Ormonde, August 1644 (not in the catalogue): additions to the printed decipherment

Status: no write-up. 175 of 200 cipher words come whole from the key (87.5%). The letter was printed with a decipherment in 1879. This folder adds three words the edition leaves in numbers, and lists the slips.

Class since 1 Jan 2027: **read (at least 75% of the cipher words)**, by the thresholds of README Conventions; the counts are unchanged. Lines that cite the 95% bar are older.

Contributed by warrofua (issue #4125; CC BY 4.0 as stated there).

## What it is

Daniel O'Neill wrote to the Marquis of Ormonde on 13 August 1644 and sent his propositions to the King in the same packet. Gilbert prints both from the Carte Papers (vol. I, part II, Appendix CIII and CIV). Most numbers of the letter have a word above them.

In the propositions, no. 10 asks that the fort of Duncannon be victualled. The answer is twelve numbers without any decipherment: 60 49 42 84 44 66 54 31 43 46 70 30. The key gives **that can bee**, with 31 and 30 as nulls.

## The key

Two alphabets of 24 letters in plain order, 42 to 65 and 66 to 89 (i = j, u = v). A letter with a figure stands for a small word (b1 that, m2 of). Three-figure numbers are names and words in alphabetical order. 30 to 41 and 90 to 99 are nulls (`key.tsv`).

| document | words whole / all | share | state |
|---|---|---|---|
| oneill13aug1644: Daniel O'Neill to Ormonde, 13 August 1644 | 172/197 | 87.3% | read in part |
| propositions1644: O'Neill's propositions to the King, answer to no. 10 | 3/3 | 100% | read |

## Checks

- The numbers were compared with images of pp. 595-597 and 599. No difference was found where the images are clear.
- The signature of the letter of 12 April 1645 (p. 653), 45 66 78 74 46 76 79 78 46 74 76 70, gives "Daniel O Neile" with the same key.
- `python replay.py` gives the text from the key.
- 183 stays open. Gilbert notes: "This is not decyphered—probably Lord Jermyn." It stands between 182 (Ireland) and 199 (the King) in an alphabetical list, so a name in I, J or K fits. That agrees with Jermyn but does not prove it.
- 6 and 7 for 60 and 70 look like a dropped zero. The words are counted as holes.

## Transcription doubts

- the manuscripts were not seen; the numbers are those of the edition.

## Remaining gaps

- oneill13aug1644.g002 `60 73 7 54` (th[e]n) - blocker: needs-physical-access: the key gives "th#n"
- oneill13aug1644.g003 `83 85 67 59 6 42 54 44 70` (subs[t]ance) - blocker: needs-physical-access: the key gives "subs#ance"
- oneill13aug1644.g007 `54 55 6` (no[t]) - blocker: needs-physical-access: the key gives "no#"
- oneill13aug1644.g014 `56 55 62 56` (pow[er]) - blocker: needs-physical-access: the key gives "powp"
- oneill13aug1644.g022 `61 54 44 46 60 42 74 78 60 64` (unce[r]tainty) - blocker: needs-physical-access: the key gives "uncetainty"
- oneill13aug1644.g027 `83 42 54 46` (s[t]an[d]) - blocker: needs-physical-access: the key gives "sane"
- oneill13aug1644.g028 `55 56` (o[r]) - blocker: needs-physical-access: the key gives "op"
- oneill13aug1644.g035 `70 46 64 70 56` (eeye[s]) - blocker: needs-physical-access: the key gives "eeyep"
- oneill13aug1644.g040 `56 58 46 56 44 54 60` (p[r]e[se]nt) - blocker: needs-physical-access: the key gives "prepcnt"
- oneill13aug1644.g045 `55 61 56` (ou[r]) - blocker: needs-physical-access: the key gives "oup"
- oneill13aug1644.g051 `k5 55 61 60` ([with]out) - blocker: needs-physical-access: the key gives "whichout"; k5 is which, k6 is with
- oneill13aug1644.g055 `62 70 58 47` (wer[e]) - blocker: needs-physical-access: the key gives "werf"
- oneill13aug1644.g058 `61 79 74 60 70 69` (uoi[c]ed) - blocker: needs-physical-access: the key gives "uoited"
- oneill13aug1644.g083 `77 79 82 71` (mor[e]) - blocker: needs-physical-access: the key gives "morf"
- oneill13aug1644.g090 `46 70 52 74 85 70 82` ([d]eliuer) - blocker: needs-physical-access: the key gives "eeliuer"
- oneill13aug1644.g106 `63 42 64 33 30` ([w]ay) - blocker: needs-physical-access: the key gives "xay"; 62 is w
- oneill13aug1644.g122 `44 55 61 78 60 82 74 46 56` (countrie[s]) - blocker: needs-physical-access: the key gives "countriep"
- oneill13aug1644.g123 `83 66 70 84 88` (sa[f]ty) - blocker: needs-physical-access: the key gives "saety"
- oneill13aug1644.g144 `b2 199` ([the] king) - blocker: needs-physical-access: the key gives "thethe king"
- oneill13aug1644.g157 `183` (#) - blocker: needs-physical-access: the key gives "#"; open code
- oneill13aug1644.g169 `44 79 77 3 85 78 74 44 42 84 70 69` (co[m]unicated) - blocker: needs-physical-access: the key gives "com#unicated"
- oneill13aug1644.g171 `3` (#) - blocker: needs-physical-access: the key gives "#"; open code
- oneill13aug1644.g188 `66 48 64` (a[n]y) - blocker: needs-physical-access: the key gives "agy"
- oneill13aug1644.g190 `70 44 52 59` (e[]ls) - blocker: needs-physical-access: the key gives "ecls"
- oneill13aug1644.g196 `74 78 71 44 58 61 59` (inf[amo]us) - blocker: needs-physical-access: the key gives "infcrus"

## Escalation

- [x] siblings: the letters of 3 October 1644, 22 February and 12 April 1645 in Gilbert (CV, CXI, CXIV) use the key; of these only the signature of the last was decoded in the review.
- [x] clear-pages: the decipherment printed above the numbers.
- [x] known-keys: this key was compared by script with the key tables in this repository; none agrees.
- [x] print: Gilbert; no other printing was looked for beyond the sources in PRIOR_ART.md.
- [x] key-rebuild: complete for the numbers used.
- [x] retry: done for the open words.
- [ ] physical: Carte Papers, xii, pp. 47 and 107, Bodleian Library.

## Who

warrofua, with Anthropic Claude: key put together from the printed words; "that can bee" in the propositions, which the edition leaves in numbers; slips and nulls sorted out (issue #4125). Reviewed for the maintainers by an AI agent. No person has checked it.
