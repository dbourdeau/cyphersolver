# Hussey, Moscow, to Wellington Koo, Peiping, R29, 24 July 1932 (catalogue 7141)

Status: read in part (16 Dec 2026), written up as docs/hussey1932.html: 26 of 29 body groups, in English, through Bentley's
Complete Phrase Code after a letter substitution (reciprocal, 13 pairs). Submitted as issue #2498 by `prinz-ai` (AI-assisted;
the tool is not named in the part of the issue read here); integrated from the issue and a reproduction by the PR review
(an AI agent, for the maintainers). Page: docs/hussey1932.html (16 Dec 2026).

Class since 1 Jan 2027: **read (at least 75% of the cipher words)**, by the thresholds of README Conventions; the counts are unchanged. Lines that cite the 95% bar are older.

## The document

One receiving form, Columbia University RBML, V. K. Wellington Koo papers (4078997), KOO-0023-015, telegram R29, Peiping
journal 0035; Columbia Global Centers exhibition vol. 1, PDF p. 20 left. Moscow origin, 24 July (catalogue date 1932-07-24),
17 charged words: the clear address PHONETTE PEIPING and fifteen ten-letter words. Handwritten note 莫斯科何士來電 (cable
from Hussey, Moscow). The ciphertext is four lines (`transcription.txt`; the scan agrees with Jason Yao's 30 groups of
issue #2186). Split each word into halves: FRANK, then 29 groups of five letters (27 distinct; KHKJE and YEZOR repeat).

## The method

`key.tsv`: apply the reciprocal substitution (pairs AT BM CG DI EO FR HY JW KZ LU NP QV SX) to the 145 letters after
FRANK and look each result up in Bentley's Complete Phrase Code (Bensinger 1921 reprint, archive.org). It was recovered by the
submitter from the ciphertext and the code list (no English glosses or guessed names; the omit-one test is a retrospective
consistency check, as he says). Applying it reproduces his table (`table.tsv`, `decryption.tsv`).

Reproduced by the PR review on 16 Dec 2026 (key applied by script; lookup in the archive.org OCR text, not saved here): of the 27
distinct body groups, 19 are found with the submitter's gloss (EFJAB, UMPET, PYOVB, HOKEF, PYJNO, REEMN, UMKYT, BIHEV, ALVIM,
KLEMF, AGWYL, DUBUS, TUGNY, ALKTO, ITWOR, APUFK, HOPAJ, UMYMO, UMBIH; AGWYL and DUBUS with OCR slips Y/I and S/8); six are
not located with their gloss in the OCR (UGDEH, WUSEL, KAVSO, HUSVO, OFJYR, OKVEG: OCR damage is the likely reason; to be
checked on the pages 212, 242, 124, 95, 156, 161); ZYZWO and ZYUZY are found as entries with no gloss (blank private
entries, p. 301). Page numbers in `table.tsv` are the submitter's, not re-checked. The sentence is coherent English.

## Reading

26 of the 29 body groups read, 34 English words by the submitter's count; with FRANK 26 of 30 groups (0.867). Not "read":
FRANK (opening, function unknown: the code runs on pp. 76 and 186 omit FRANK and RFTPZ), the two blank entries ZYZWO (KHKJE,
twice) and ZYUZY (KHLKH). A name fits each blank in the sense; the submitter proposes Karakhan from the Soviet-Chinese
talks of July 1932 (Koo to Karakhan, 21 June; Politburo protocol 108, 16 July; Hussey's letter of 23 July). That is an outside
inference, not in the cipher, and is not checked here. The catalogue date 24 July 1932 is the only date this page may give.
Contradiction check: "25th July" in a form of 24 July is the promised date of an answer, not an error.

Prior art: Jin Guangyao, 近代史研究 1999(2), p. 311 n. 2, cites the 20 and 24 July telegrams (his claim; the PDF was not opened
here); no running decryption. Nothing earlier in the repository (Bentley appears in `coahuila1906`, `cobham1588` and `charlesi`
as another text's source; `wellington1922` and `wellington1922b` are different telegrams). The review of #2186 left the cable
unread, and catalogue 7141 recorded the structural note only (indicator FRANK, 29 groups, leading-pair collisions).

## Transcription doubts

- none beyond the submitter's: the four lines were transcribed by prinz-ai and agree with Jason Yao's 30 groups (#2186). read: as `transcription.txt`; checked: transcription (two independent transcriptions agree); the scan was not opened by the PR review, and the decode gives a continuous English sentence, which would break on a wrong letter in most positions.

## Remaining gaps

- FRANK, the opening indicator (blocker: no-key-material; function unknown; Bentley suggests COLOC as an optional indicator on p. v).
- KHKJE x2 -> ZYZWO and KHLKH -> ZYUZY, blank private entries of the code book (blocker: no-key-material; needs Koo's own
  code book; Fudan box 290 folder 5 is a lead, not shown to be this one).

Checks owed on the reading (not unread pieces): the six glosses not found in the OCR text (UGDEH, WUSEL, KAVSO, HUSVO, OFJYR,
OKVEG) and all page numbers are the submitter's; read pp. 8, 95, 124, 156, 161, 212 and 242 of the scan of Bentley.

## Escalation

- [x] siblings: the 20 July telegram of the same exchange is not in this folder; Jason Yao's 30 groups (#2186) agree with the transcription.
- [n/a] clear-pages: the telegram has no clear text beyond the address.
- [x] known-keys: Bentley's Complete Phrase Code, 1921 printing (this reading); Koo's own code book (Fudan box 290 folder 5) not seen.
- [x] print: Jin Guangyao 1999 cites the telegrams; no running reading found.
- [n/a] key-rebuild: the three blank entries and FRANK have no value in the printed code and no text to give one.
- [x] retry: every group re-run by script with the key (16 Dec 2026); the blanks stay blank.

## Credit

`prinz-ai` (issue #2498): the letter substitution, the Bentley lookups and the reading (name not given beyond the handle). Yao's
30 groups (#2186) were an independent transcription. Image: Columbia University RBML (a snip of the telegram only; no crop stored here).
