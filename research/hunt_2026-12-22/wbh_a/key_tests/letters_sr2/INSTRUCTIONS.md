# Transcription pass: Polish intercepts of 1920-21 (letter ciphers)

You are transcribing handwritten Polish radio-intercept forms ("Radjotelegram", Toruń and other stations), CAW-WBH
I.301.8.660. Each form carries one or two messages in five-letter cipher groups (Latin letters, cursive hand), with
a printed heading (Z = from station, do = to station, odebrano dnia = received on, godz. min., przez = by operator,
Fala, Dopiski służbowe = service notes) and a handwritten preamble line (e.g. "nr 408 vesha 569 salambo chetyre chetyre
dva dva vosem otop ..."), in which numbers and indicators are often spelled out in Russian words (odin, dva, tri, chetyre,
piat, shest, sem, vosem, deviat, nol) and words like "otop", "otp", "tochka", "skoba", "w" + number (word count) occur.

Images: `C:/Users/dbour/AppData/Local/Temp/claude/s/588975942831/scratchpad/wa2/img/`
- `pP_NNN_a.png` = top 55% of part P, PDF page NNN; `pP_NNN_b.png` = bottom 55% (they overlap by 10%: do not double the
  overlapping lines). `pP_NNN.png` = whole page, 1800 px high. Neighbouring pages (two before, two after): `nP_NNN.png`.
- Read the two halves for the letters; use the whole page only for layout. Use the Read tool on the PNGs. If a letter
  is hard, you may crop and enlarge with Python/PIL (pymupdf is installed too: the PDFs are in
  `C:/Users/dbour/AppData/Local/Temp/claude/s/588975942831/scratchpad/wbh2/I_301_8_660_P.pdf`, 1-based page NNN), and
  write crops only into `C:/Users/dbour/AppData/Local/Temp/claude/s/588975942831/scratchpad/wa2/crops_<your pass>/`.

Your job list is a JSON file (given in your task). Each job: `rec` (record number), `pages` (in reading order; the
sheets of one message are sometimes bound out of order: that order is already applied), `locate` (how to find the
message on the first page), `out` (file stem).

For every job, write `C:/Users/dbour/cypher-hunt500b/research/hunt_2026-12-22/wbh_a/transcripts/<out>.<PASS>.txt`
(PASS is given in your task) **immediately after finishing that job** (do not batch), in exactly this form:

```
# rec: 7
# pages: p1_025
# from_station: <the Z field as written, e.g. msp>      to_station: <do field>
# received: <odebrano dnia / godz. / przez, as written; "blank" if empty>
# file_number: <large number written in the right-hand box, e.g. 3025, and any other numbers in the heading area>
# preamble: <the full handwritten preamble line(s) before the cipher groups, letter for letter, as written>
# preamble_read: <your reading of it: serial number, outgoing number, word count wNN, indicator digits, system word, address>
# closing: <everything after the last cipher group: final number group, signature, dates, clear text, as written>
# notes: <every other mark on the sheet that is not printed: pencil or ink notes, numbers, underlinings, interlinear or
#   marginal writing, any letters or words written above/below the groups, faint pencil included; say "none" only if you
#   looked and there is none. Note whether anything looks like a decipherment, translation or plain-text word.>
# neighbours: <ONLY IF YOUR TASK SAYS SO: for each neighbouring page nP_NNN, one line: what it holds (other cipher
#   message / clear text / decipherment / blank) and whether anything on it is a decipherment, translation or clear copy
#   of THIS message>
# groups: <number of cipher groups you transcribed>
# doubts: <list of group numbers (1-based, counted over the whole message) whose reading is doubtful, with alternatives,
#   e.g. "14 iyszn/iyozn; 22 ?=a or o">
== p1_025
<cipher groups line by line as on the sheet, separated by single spaces, lowercase; unreadable letter = ?>
== <next page>
...
```

Rules:
- The cipher body holds ONLY the cipher groups (not the spelled preamble, not the closing indicator number group if it
  is written in figures - put that in `closing`, but if letter groups follow, they stay in the body).
- Transcribe what is written, not what you think it should be. Groups are not always five letters; keep them as written.
  Cursive pitfalls: u/n, m/w (Polish hand: w is often like a round u+u), e/c, a/o, r/v, i/e, h/k, t/l, g/q, z/x, s.
  Look at the dots on i. Mark letters you hesitated over in `doubts`.
- If the message continues on a later page in your list, carry on; if a page holds another message too, take only ours
  and say so in notes.
- If the job's `locate` text does not match anything on the first page, say so in notes and transcribe the letter message
  that best fits, explaining.
- Work alone: do not open other files in the `transcripts/` folder or anywhere else in the repository; do not read
  any `ready.json`, `messages.json`, `key_tests` or `paging_notes`. Your transcription must be independent.
- Do not run git. Do not start other agents. Write nothing else in the repository.
- Final reply: under 100 words: jobs done, any job you could not do, anything that looked like a decipherment.
