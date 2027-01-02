# Intercepted police cipher telegram, East Waterford, early February 1921 ("FROM D. I."): decoded, not read

Status: decoded, not read (Brice Dudout, with Claude agents, 22 Dec 2026). The page was already known here: Andrew
Beling transcribed its second message on 14 Dec 2026. A frozen keyword search in the R.I.C. letter
cipher layout gives the alphabet of the word ORANGEROOT (the same alphabet as ORANGES), above all 2,000 shuffled-key
controls (p = 0.0005, margin 0.10 per quadgram). A blind AI reader picked the decode out of four controls and split it
into words: 28 of 100 body positions are in words (managers, and, no, members, or, ranks), the rest is holes. The text
is not read. No person has checked the decode.

## Who read it before

No reading is in the file: G.H.Q.'s answer is the handwritten note "Neither of above will work." on the same sheet,
and its letter of 10 Feb 1921 (same file, PDF pp. 5-6) says a message sent earlier "cannot be deciphered" and sends the
brigade the figure and letter ciphers then in use. Not in this repository by its cipher groups (22 Dec 2026). The second
message on the same page (7.5 P.M. 5/2/21, "TROOPS. MULLINAHONE.") is message W2 in Andrew Beling's
`targets/oxfords1921/work/transcription.txt`, and `targets/aerial1921/work/wsolve.py` is headed "Tools for the
Waterford test (14 Dec 2026)". Andrew Beling answered on pull request 3131 (22 Dec 2026): that test, from a separate
transcription, had ORANGEROOT in the same layout as its best dictionary result, with a matching text; it fell short of
the test's pass mark, was filed as a miss and was not published. Beling gives the credit for the key to Brice Dudout.
The one difference is the second letter of group 8 ("?" there, O here). Mahon and Gillogly, *Decoding the IRA* (2008), deal with the
I.R.A.'s own transposition ciphers of the later 1920s (from reviews and the publisher's description; the book itself
was not seen).

Catalogues, 22 Dec 2026:

- **HCPortal** (ai.hcportal.eu/register, JSON export, searched as text for the archive, the places and our target names): only `gowna1920` from the Collins Papers, nothing on this telegram.
- **Cryptiana** (its main index page, and one web search): no entry on Ireland, the I.R.A. or the R.I.C. Other pages of the site were not opened.
- **DECODE: nothing.** In the review of pull request 3131 (22 Dec 2026) the RecordsList keyword search was run for Waterford, Ireland, Irish, Dublin and Collins: no record of this telegram.

## Document

- **Archive:** Military Archives (Óglaigh na hÉireann), Dublin, Collins Papers, IE-MA-CP-05-02-12, PDF p. 4 (archive
  no. IV): https://www.militaryarchives.ie/uploads/MAC-002/IE_MA_CP_05_02_12.pdf#page=4 . Free online PDF; no image
  copied here.
- **The sheet:** typed letter "WATERFORD. February 7th. 1921." to "D/I. DUBLIN" (stamped 14 FEB and "Rec'd 10 FEB
  1921"), signed for the O/C, E. Waterford Bde., I.R.A.: "I enclose herewith copies of enemy coded telegraph messages
  which have come into our hands. Can you help us to decipher them?" The first message, ending "FROM D. I.", is this
  target; the second is the Mullinahone message (above).
- **Sender:** "D. I." is a District Inspector of the R.I.C.; the addressee is not given. Date: before 7 Feb 1921.

## System and key

- **The R.I.C. letter cipher**, as read in `targets/nenagh1921` (PASTURE), `targets/aerial1921` (MICHAEL) and
  `targets/gowna1920` (INTERVAL): a reciprocal alphabet from a keyword in the period layout, with the first three and last
  three letters dummies. We owe the system, the two G.H.Q. set-ups and the dummy rule to those folders (Andrew Beling;
  Larry Beck and Brandon Murphy for gowna1920).
- **Key** (`key.tsv`): ORANGES / ORANGEROOT in the 9 Mar 1921 layout: ORANGESBCDFHI over ZYXWVUTQPMLK, I for itself.
  ORANGEROOT is what the list held; ORANGES gives the same alphabet but was not in the list (seen after the run).
  "Orange" as an R.I.C. keyword in Feb 1921 is a hypothesis, not a finding.
- **Dummies:** UWD ... NML decode enm ... wdf.

## Method

All work by Claude agents (lead: Claude Opus; checks: Claude Opus and Claude Sonnet subagents) for Brice Dudout, 22 Dec 2026. Files in `work/` (see `work/README.md`).

1. Transcription from the archive PDF; a second, blind transcription by a fresh subagent given only page renders: identical.
2. Plan (`work/PLAN.md`) hashed before any decoding (`work/FREEZE.sha256`, SHA-256, no RFC 3161 stamp): 243,852 keywords, four systems (police alphabet, Vigenère family, columnar transposition, Playfair), 2,000 shuffled-key controls each rerunning the whole search.
3. Result: police alphabet, ORANGEROOT, -5.406 per quadgram; best control -5.506; 0 of 2,000 controls at or above. The other systems are under their controls.
4. Blind reading check: decode mixed with four control decodes, picked as the only genuine one (80%); a second blind reader, given only the decode, split it into words (`reading.md`).

## A restitution that is not a reading (hypothesis for a human reader)

The lead agent, knowing the key and the context, aligned the decode on "report names managers and employers creameries
and cooperative stores who are members of IRA give ranks and details": 71 of its 98 letters line up with the decode; the rest would need
copying slips (e for f, d or o for u, y for x and others). This was not made blind and is not used for any count. It is
given so that a human reader can test it against the decode.

## Transcription doubts

- Group 8, second letter - read: O; checked: image, both transcriptions; a heavy O typed over another letter (X, K or R, not identifiable). The copyist put the group in parentheses with '?'.
- Six typed '?' - read: unknown; checked: image; the copyist's own marks for illegible letters; they decode to '?'.
- Group 4 XWYXVU - read: six letters as typed; checked: image, both transcriptions; a letter too many in that group, or a slip in grouping.

## Remaining gaps

- Most of the text: 72 of 100 body positions in holes. Blocker: the copy (six letters already illegible to the copyist, likely more slips) and no human reader yet.
- The key: found by a dictionary search with a thin margin (0.10 per quadgram); the cipher letters A, B and F never occur, so their values rest on the layout alone.
- Sender's station and addressee: not in the copy.

## A related lead, not part of this target

"To H.C. Limerick" (IE-MA-CP-05-02-17 p. 2, item 2, Offaly No. 2 Brigade, 29 Apr 1921, 74 letters, handwritten): Playfair
with the keyword JASPONYX, -5.586 against a best control of -5.686 (0 of 2,000). The decode begins "atrength
denttleinsters offibars five z whers gevents xix detach x get my", which a blind reader split with 20 of 74 letters in
exact words and 20 in slips (strength, where, events) and called real English at only 55%. Not submitted as a reading.
Two other ciphers in the same run gave nothing: Mallow (IE-MA-CP-05-02-08 p. 12) and "To H.C. Nenagh" (05-02-17 p. 2, item 3).

## Escalation

- [x] siblings: the Mullinahone message on the same page (Beling's W2) was not rerun here; Mallow, Limerick, Nenagh were run under the same plan.
- [x] known-keys: the 14 police keywords of the period (PORTSAID, PERSIAN GULF, CUMBERLAND, SICAMORE, PASTURE, INTERVAL, MICHAEL, REMOVAL and others) were in the list; none is this key.
- [x] DECODE: keyword search, nothing (above).
- [ ] human reader: wanted.

## Readings on ww1ciphers.com, from George Lasry's requests of 31 December 2026

His records are copied into [ww1ciphers_lasry.md](ww1ciphers_lasry.md) with their credit lines. Measure: `research/ww1ciphers_lasry_2026-12-31/measure.py`.

- [East Waterford Brigade, enclosure of 7 February 1921](https://www.ww1ciphers.com/m/3881) (his count: 24 of 24 (deciphered)). 90% of his words stand without brackets; our key on our transcription gives 30% letter for letter. The rest depends on corrections or values we do not have from our own copy. State kept (decoded, not read).

## Readings on ww1ciphers.com, from George Lasry's requests of 2 January 2027

His records are copied into [ww1ciphers_lasry.md](ww1ciphers_lasry.md) with their credit lines. Measure: `research/ww1ciphers_lasry_2027-01-02/measure27.py`.

- [East Waterford Brigade, enclosure of 7 February 1921](https://www.ww1ciphers.com/m/3881). 90% of the words of his text stand without brackets. Our own key on our own transcription gives 30% letter for letter. State kept.
