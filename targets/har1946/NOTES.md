# Personnel Report Signed "Har", 4 June 1946 (Catalogue #13072)

**Status: in progress** (read in part: key `[2, 7, 11, 17]` fully recovered; 26 cipher spans, 242 letters; **40 of 51 cipher words exact = 78.4%**; 4 words unread, 7 words with a slip or a blurred letter in brackets).

Class since 1 Jan 2027: **read (at least 75% of the cipher words)**, by the thresholds of README Conventions; the counts are unchanged. Lines that cite the 95% bar are older.

> **Changed after the PR review, 29 December 2026 (#4711).** The scan was compared again. Four words were given as the key wants them, not as typed: `іщьріщдсь` (Гологор[а]х, not `іщьріщдї`), `ценштв` in entry 3 (згин[ув], not `ценшжд`), `іісбпи` in entry 4 (згин[у]в, not `іісбхи`), and the last letter of the transfer line (a blot without a breve, not `й`). The subtitle `Днхкі лнафи` was added as "Вик[а]з же[р]тв" (list of victims): 8 of 10 letters fit the key at phase 0, `к` stands for `о` and `а` (or a blot) for `д`. The count went from 44 to 40 of 51.

> **The names.** The report is a page of a security-service file about private people, whose families may be living. Their surnames and forenames are given by initials, and their birth dates by the year, in every file of this folder (maintainers, 31 December 2026). Cover names are kept. The cipher signs are kept as they stand on the sheet; the masked words were exact before they were masked and are counted so.

## Document & Source
- **Archive & shelfmark:** Sectoral State Archive of the Security Service of Ukraine (ГДА СБУ), Kyiv, f. 13, spr. 376, vol. 49, doc. 49-091, f. 312.
- **Online scan:** Electronic Archive of the Ukrainian Liberation Movement (`avr.org.ua`), record [6487](https://avr.org.ua/viewDoc/6487) (1 typewritten carbon-copy leaf, faint/smudged in several lines).
- **Date & author:** 4 June 1946 (`Постій, 4.VI.1946 р.`), signed `/-/ ГАР` ("Har"), OUN Security Service personnel report covering four fallen members (1945–1946) and one district transfer.

## Prior Work
- D. Bourdeau noted this key on 23 December 2026 in `research/hunt_2026-12-23/east_db/held.json` (catalogue #13072). This folder is an independent re-solution and full write-up (`first_break: false`).

## Cipher System & Key
- **System:** Period-4 polyalphabetic Caesar shift **`[2, 7, 11, 17]`** over the standard pre-1990 32-letter Ukrainian alphabet (`а б в г д е є ж з и і ї й к л м н о п р с т у ф х ц ч ш щ ю я ь`, without `ґ` and with `ь` at position 31).
- **Phase rule:** The 4-step key runs continuously across multi-word cipher spans (including enciphered `в с.` and `пс.`), with each independent passage starting at a fixed phase `0..3` (`key.tsv`).

## Decrypted Content
- **Subtitle:** probably "List of victims" (`Днхкі лнафи` = `Вик[а]з же[р]тв`).
- **Entry 1:** `[...] M.`, pseud. **Chavun** (`щжкжп`), born 1921 in **Ostrivchyk** (Krasne district, Lviv oblast), OUN member since 1941, UPA platoon leader and battalion gendarmerie (1944), from March 1945 co-worker (`співпра[...]м`) of the district SB cell (`окружного звена СБ`), **perished in the village of [...]** (`згинув в с. [...]`) in Brody district.
- **Entry 2:** `[...] Ya.`, pseud. **Oleh**, born 1925 in **Holohory** (Krasne district), OUN member since 1941, **perished** as **super-district SB officer** (`Згинув надрайоновий СБ`) on 24 December 1945 in Novosilky.
- **Entry 3:** **S. Zh.** (surname and forename run on without a break), pseud. **Zenko** (`цжфхв`), born 1926 in **Holohirky** (`д т.лвнхлштсс` -> `в [с]. Гологірки`, clerk slip `т.` for `ш.`), Krasne district, OUN member since 1943, **district SB [officer], perished** (`районовий СБ згинув`, preceded by an overtyped false start on the carbon copy) on 9 March 1946 in Liashky Korolivski (Hlyniany district).
- **Entry 4:** **D. R.**, born 1921 in **s. Yavora** (`у.еквтж`), pseud. **Malyi** (`ожцчл`), OUN member since 1941, **collaborator of the super-district SB cell; perished** (`Співробітник надрайонового звена СБ. Згинув`) in Brody district on 3 February 1946.
- **Transfer:** Transferred from district 25.VIII to district 20.VII: 1. **Chaban to [post of] district SB [referent]** (`Чабан на районового СБ`).

## Transcription Notes & Slips
- The author compared the spans against 5x–8x enlarged crops of record 6487.
- **Entry 3 village (`E3_vil`):** The sheet prints `д т.лвнхлштсс` (`т.`, not `ш.`), which decodes mechanically to `в л. Гологірки`; the clerk slip `т.` for `ш.` is preserved in `transcription.txt` and bracketed as `в [с]. Гологірки` in `reading.md`.
- **Entry 1 line 4:** `уцтрсчї` (`співпра`) is followed by a 6-letter carbon-smeared span (`і????х`), then `чвмчбхпхлв` (`-м окружного`), `іинбвшй` (`звена СБ`), `ценшжд` (`згинув`), and line 5 `и ь` (`в с.`). Because `чвмчбхпхлв` starts cleanly at phase 2 (`ч` = `м`), the blurred 6-letter span represents the medial letters of `співпра[цівнико]м` (likely with one dropped or overtyped keystroke); only the legible `співпра` and `-м` are claimed as read, leaving `співпра[...]м` as 1 hole.
- **Entry 3 line 2:** Immediately before `Тжфвпхкчл шй` (`районовий СБ`), an overtyped/struck-out false start (`Тх...`) appears on the carbon copy; it is a typist self-correction rather than a separate word.

## Remaining gaps
- **Subtitle (2 words, `Днхкі лнафи.`):** "Вик[а]з же[р]тв" with two letters that do not fit; both words count as not exact (`ambiguous`).
- **Slips and blots (5 words):** `т.` for `ш.` and `ценштв` in entry 3, `іщьріщдсь` in entry 2, `іісбпи` in entry 4, the last letter of the transfer line. The sense is clear; the words are bracketed.
- **Entry 1 surname (1 word, `М?цйщ?амню`, 10 letters):** Medial letters are blurred by carbon bleed and do not give the surname letter by letter (`illegible`). A guess at the surname is not recorded here.
- **Entry 1 line 4 medial tail (`і????х`, 6 letters) and line 5 Brody-district village (`о?????`, 6 letters) (2 words):** Heavily smeared carbon ink obscures the interior letters (`illegible`).
- **Entry 2 surname (1 word, `Ахш?м`, 5 letters):** Fourth letter is blurred; neither phase 0 nor phase 3 gives a secure surname (`ambiguous`).

## Escalation
- A higher-resolution scan or physical inspection of HDA SBU f. 13, spr. 376, vol. 49, f. 312 (or a ribbon copy in another OUN/UPA archive file) would resolve the smeared letters in Entry 1 (surname, `і????х`, Brody village) and Entry 2 (surname) and clarify the subtitle `Днхкі лнафи.`.

## Verification
- **Replay:** `docs/_replay.py har1946 --check` gives every difference between key output and reading as marked (`replay.tsv`), 0.0% unmarked.
- **Statistical control:** `control.py` evaluates `[2, 7, 11, 17]` across all 26 spans (242 letters) against 5,000 random period-4 keys (`0..31`) on a disjoint Ukrainian bigram LM (`z = 13.40`, `0/5000` exceedances).
