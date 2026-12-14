# Vol. 11 fr. 0046, upper telegram (11 April 1865, Surget to Maury): proposed reading of the nine unread groups

Proposed 6 December 2026, pending community review. Contributed by Peter Kovacs (GitHub: kovapete), who directed and
coordinated this AI-assisted research. The transcription, decryption, checks and write-up were made by an AI model
(Claude, Anthropic) working under his direction; a secondary assessment was made by ChatGPT (OpenAI), see Evidence 4.
No person has checked the reading.

Builds on: the folder and key (WAINUT, 27 Oct 2026), and the four blind transcriptions of this telegram and the
reading of its groups 1-4 and 14-21 (Andrew Beling, with AI agents, 15 Nov 2026, `blind_2026-11-15/`), integrated by
the maintainers. Their files are not changed.

## The gap
`NOTES.md` (15 Nov 2026) and catalogue entry 681: "fr. 0046 upper telegram still has nine unread words" (groups 5-13,
between "brought" and "and quite a number of"). The folder's decryption file already noted, without counting them,
that group 9 read as XFVXOFI gives PRIVATE "at a phase one place behind" the run, and group 13 with T gives GOODMAN
(Andrew Beling, 15 Nov 2026). This proposal finds the reason for the one-place offset and reads the whole stretch.

## Proposal
Groups 5-13 hold 39 cipher letters, not the 40 of the blind transcriptions: group 6 is one letter (M), its second
stroke being a flourish. With the folder's key and convention, unchanged, the 21 groups then read continuously:

ONE [?OF] THE [?TRAINS] (from Mobile last night brought) OUT [?A] [?CARLOAD] [?OF] PRIVATE FREIGHT FOR MR GOODMAN
(and quite a number of) BALES OF COTTON FOR THE RAIL ROAD COMPANY.

Files: `v11-0046a-maury_transcription.txt`, `_decryption.txt`, `_reading.md` (this folder; they supersede the
folder-level files of the same name if accepted), `decrypt.py` and its output `decrypt_output.txt`.

## Evidence
1. **Phase fixed from outside the stretch.** Groups 1-4 read from key index 0 (14 letters); group 14 (JBFXA) reads
   BALES only at key index 8, and groups 14-21 follow. So groups 5-13 hold 39 letters (mod 15). `decrypt.py` part 2.
2. **Order of finding.** With the blind readers' letters decrypted at every key index, XFVXOFI gave PRIVATE and YWF
   gave FOR at the indices that 39 letters predict (27 and 41). FREIGHT, MR, GOODMAN, then OUT A CARLOAD OF were read
   at the indices that follow; no key or convention was changed.
3. **Letters.** 32 of the 39 letters were recorded by at least one of the four blind readers of 15 Nov 2026 (as first
   reading or alternative). The 7 others are three letter forms (`decrypt.py` part 3; positions in the transcription
   file):
   - W, groups 5, 10, 11 (read N, J, I, H). Group 2 (SW = OF, already in the reading) needs the same W and no reader
     recorded it there either; the four letters have the same shape on the image.
   - T, groups 12, 13 (read I, F, J). T read as F is listed among this clerk's confusions in `NOTES.md`.
   - I, groups 7, 8 (read C, D, G, L): a small hook and a separate tall loop. The clerk's plain I (groups 9, 10) joins
     a base curl and a stem in one stroke. This is the weakest point: read as C the two words give CARLOUD IF.
4. **Secondary AI-assisted assessment (non-blind), reported by the contributor, 6 Dec 2026.** ChatGPT (OpenAI) was
   given the NARA link, crops of the frame and a verification pack that included this proposed reading, the key and
   alignment and the earlier transcriptions. It reproduced the arithmetic and the continuous key alignment and found the
   21 groups coherent English; its visual review supported the reading and left the two I letters and the one-letter
   group 6 uncertain. Limitations: it is not blind (it saw the proposal and the arguments for it), it is an AI model,
   not a person or a palaeographer, its letter judgements rest largely on the same crops, and its report is not
   attached. It is a consistency check, not an independent decipherment.

## Corrections made while preparing this contribution
- The reader lists in an earlier verification pack (6 Dec, not in the repository) gave the readers of group 5 letter 2
  as J, I, Y, H and of group 11 letter 2 as N, H, O. From `../v11-0046a-maury_transcription.txt` they are N, J, I, H and
  N, H (with H's YHOA aligned Y-H-O-A). Corrected here and in `decrypt.py`; the reading is unaffected.
- All departures from the blind transcriptions are listed in `v11-0046a-maury_decryption.txt` (status C, A, L) and in
  `NOTES.md` `## Transcription doubts`.

## Publication checks (6 Dec 2026; a search that finds nothing is not proof of absence)
- OR I/49/2, full text (archive.org `warofrebellion014902rootrich`): "Goodman" only as W. A. Goodman, AAG to Chalmers
  (index) and as a place on the Big Black; "private freight" only in a Union report; "load of private" none.
  pp. 1223-1226 print other Meridian telegrams to Maury of 10-11 April, not this one.
- csa-railroads.com (`NA,_DAMEL_4-11-65.htm`) transcribes the clear telegram to Maury on the facing page (guards on
  trains), not this one. Web searches for the plaintext found nothing.
- Not checked: Papers of Jefferson Davis, Kahn, Gaddy, newspapers of April 1865.
- Repository: no issue or pull request after #676 (15 Nov) works on the fr. 0046 upper telegram; the
  `v11-0046a-maury_*` files are unchanged since they were added.

## Images
NARA RG 109 ch. II vol. 11 frame 0046, https://catalog.archives.gov/id/12127054 (U.S. federal record, public
domain); the frame was viewed in a browser, and no image is committed. SHA-256 of the frame as recorded in
`source_audit_2026-11-12/SOURCES.json`: d458c966d1339199f2b715d406e61d42dd7648779d6df8e9987180f32fed77f7.

## Not changed
Key, convention, the other telegrams, `profile.json`, `catalogue.json`. The reading review, the document's state and
its entry in `outcome.texts` are the reviewers'.
