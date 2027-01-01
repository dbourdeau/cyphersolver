# Catalogue 3643: chapter captions of an Odd Fellows ritual booklet, copied by the Bureau of Investigation, 1919

Status: read (26 of 26 letters).

## What it is

On 8 July 1919 Florence Skadden, a Special Employe of the Bureau of Investigation in Washington, reported on a booklet "in code" that Special Agent Stroud of Milwaukee had sent in (NARA RG 65, M1085, roll 324, frames 0060-0061, case 7510). She copied the captions of its chapters and a note on the fly leaf: portions in parentheses "are not to be spoken", and "In effect July 1, 1908". Members of fraternal orders whom she and Agent Weiskopf interviewed would not reveal their secrets but thought the booklet belonged to some fraternal order. Agent Weiskopf of the Military Intelligence Department (no first name in frames 0060-0061) was still trying to solve it with known codes. No later report in the case (frames 0040-0140) names the order.

The WWI Cipher Repository listed the item as "Code not identified" when this reading was made (16-17 Dec 2026; PR #2591 opened 17 Dec 2026, 11:03 UTC). On 18 Dec 2026 the entry (now "Odd Fellows code booklet", https://www.ww1ciphers.com/message/nara-rg65-m1085-r324-0060-odd-fellows) carried a "Modern decryption by Vincent Johansson, December 2026" with the same reading. Order of the two pieces of work unknown; no priority claimed (PRIOR_ART.md).

## The system

A first-letter code, the usual way lodges printed their ritual: each letter is the first letter of a word. A member who knows the words can follow it; an outsider sees only letters.

## Reading

    The Unwritten Work,
    Initiatory
    First Degree, or the Degree of Friendship,
    Second Degree, or the Degree of Brotherly Love,
    Third Degree, or the Degree of Truth,

The key is the repeated O T D O ("or the degree of") after F D, S D and T D, each time followed by the initials of the next Odd Fellows virtue in order: F (Friendship), B L (Brotherly Love), T (Truth). The subordinate lodge of the Independent Order of Odd Fellows confers these degrees in this order: Initiatory, Friendship, Brotherly Love and Truth (Grand Lodge of Ohio, "Structure of Odd Fellowship", https://www.ioofohio.org/structure-of-odd-fellowship, a present-day page, seen 18 Dec 2026). That "the unwritten work" is the Order's own term for the secret signs and passwords is not from a source here and was not checked. So the booklet was an Odd Fellows ritual book, in effect from 1 July 1908 as its fly leaf says, not spy material.

## Transcription doubts

- C2 "I" - read: Initiatory; checked: image (NARA frame 0060, enlarged), decode; it stands alone on its own centred line, so it is a caption of its own, not part of "I F D" as the WWI Cipher Repository groups it. It could instead be a chapter number (I), but four chapters for the four lodge degrees fits Initiatory.
- none other: the captions are typed and clear on the frame.

## Checks

- `python3 replay.py --write`: the 26 letters are the first letters of the 26 words of the reading; decryption.txt written.
- `python3 control.py`: the real captions fit all 6 parts of the degree pattern; 20000 shuffles of the same letters into the same line lengths fit at most 1.
- `python3 docs/_replay.py oddfellows1908 --check`: reproduces; every letter after the first of each word is marked as supplied.

## Who

William L. L. Williams V (williamsv) directed the work. Anthropic Claude (Duet agent) proposed the reading; Anthropic Claude Opus 5.5 transcribed the NARA frame, searched the rest of the case file and built this folder. Vincent Johansson (contributors.json johansson) published the same reading on the WWI Cipher Repository, dated December 2026, seen here 18 Dec 2026; credited as a prior solution with priority unknown.

## Credit order (31 December 2026)

The order is now known: ww1ciphers.com published Vincent Johansson's reading on 17 December 2026, 15:15 UTC, four hours after pull request #2591 was opened (11:03 UTC). William L. L. Williams V was first, and the repository now says so (https://www.ww1ciphers.com/m/10555). Vincent Johansson's is an independent later reading. This replaces "priority unknown" above and in PRIOR_ART.md. (request R010 in `research/ww1ciphers_lasry_2026-12-31/`)
