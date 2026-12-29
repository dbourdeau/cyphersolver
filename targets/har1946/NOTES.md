# Personnel Report Signed "Har", 4 June 1946 (Catalogue #13072)

**Status: in progress** (read in part: key `[2, 7, 11, 17]` fully recovered; 25 legible cipher spans / 232 cipher letters — 231/232 exact, 1 marked clerk slip in `E3_vil` — giving **44/51 = 86.3%** of cipher words read exact; 6 words remain unread as `[...]` and 1 clerk slip `т.` for `ш.` is marked `[с].`).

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
- **Entry 1:** `[...] Mykhailo`, pseud. **Chavun** (`щжкжп`), born 7 May 1921 in **Ostrivchyk** (Krasne district, Lviv oblast), OUN member since 1941, UPA platoon leader and battalion gendarmerie (1944), from March 1945 co-worker (`співпра[...]м`) of the district SB cell (`окружного звена СБ`), **perished in the village of [...]** (`згинув в с. [...]`) in Brody district.
- **Entry 2:** `[...] Yaroslav`, pseud. **Oleh**, born 6 July 1925 in **Holohory** (Krasne district), OUN member since 1941, **perished** as **super-district SB officer** (`Згинув надрайоновий СБ`) on 24 December 1945 in Novosilky.
- **Entry 3:** **Stepan Zheliasko** (`Ийцмусщ` = `Желяско`, seamlessly continuing into `ефйюоп` = `Степан`), pseud. **Zenko** (`цжфхв`), born 12 September 1926 in **Holohirky** (`д т.лвнхлштсс` -> `в [с]. Гологірки`, clerk slip `т.` for `ш.`), Krasne district, OUN member since 1943, **district SB [officer], perished** (`районовий СБ згинув`, preceded by an overtyped false start on the carbon copy) on 9 March 1946 in Liashky Korolivski (Hlyniany district).
- **Entry 4:** **Dmytro Romanyshyn**, born 28 October 1921 in **s. Yavora** (`у.еквтж`), pseud. **Malyi** (`ожцчл`), OUN member since 1941, **collaborator of the super-district SB cell; perished** (`Співробітник надрайонового звена СБ. Згинув`) in Brody district on 3 February 1946.
- **Transfer:** Transferred from district 25.VIII to district 20.VII: 1. **Chaban to [post of] district SB [referent]** (`Чабан на районового СБ`).

## Transcription Notes & Slips
- All 25 transcribed spans (232 letters) were verified against 5x–8x enlarged crops of record 6487.
- **Entry 3 village (`E3_vil`):** The sheet prints `д т.лвнхлштсс` (`т.`, not `ш.`), which decodes mechanically to `в л. Гологірки`; the clerk slip `т.` for `ш.` is preserved in `transcription.txt` and bracketed as `в [с]. Гологірки` in `reading.md`.
- **Entry 1 line 4:** `уцтрсчї` (`співпра`) is followed by a 6-letter carbon-smeared span (`і????х`), then `чвмчбхпхлв` (`-м окружного`), `іинбвшй` (`звена СБ`), `ценшжд` (`згинув`), and line 5 `и ь` (`в с.`). Because `чвмчбхпхлв` starts cleanly at phase 2 (`ч` = `м`), the blurred 6-letter span represents the medial letters of `співпра[цівнико]м` (likely with one dropped or overtyped keystroke); only the legible `співпра` and `-м` are claimed as read, leaving `співпра[...]м` as 1 hole.
- **Entry 3 line 2:** Immediately before `Тжфвпхкчл шй` (`районовий СБ`), an overtyped/struck-out false start (`Тх...`) appears on the carbon copy; it is a typist self-correction rather than a separate word.

## Remaining gaps
- **Subtitle (2 words, `Днхкі лнафи.` or `Дихкі лнафи.`):** Letters are mostly visible on the enlarged scan, but none of the four phase offsets under `[2, 7, 11, 17]` yields a clear Ukrainian phrase (possible cipher/typist error or different key offset); left unread (`unresolved`).
- **Entry 1 surname (1 word, `М?цйщ?амню`, 10 letters):** Medial letters are blurred by carbon bleed and do not yield an identifiable surname under `[2, 7, 11, 17]` (`illegible`).
- **Entry 1 line 4 medial tail (`і????х`, 6 letters) and line 5 Brody-district village (`о?????`, 6 letters) (2 words):** Heavily smeared carbon ink obscures the interior letters (`illegible`).
- **Entry 2 surname (1 word, `Ахш?м`, 5 letters):** Fourth letter is blurred (`Ахшом`/`Ахшем`/`Ахшсм`); phase 0 gives `Яон?к`, phase 3 gives `Мус?я`, neither securely confirmed as the surname (`ambiguous`).

## Escalation
- A higher-resolution scan or physical inspection of HDA SBU f. 13, spr. 376, vol. 49, f. 312 (or a ribbon copy in another OUN/UPA archive file) would resolve the smeared letters in Entry 1 (surname, `і????х`, Brody village) and Entry 2 (surname) and clarify the subtitle `Днхкі лнафи.`.

## Verification
- **Replay:** `docs/_replay.py har1946 --check` confirms 231/232 legible cipher letters exact (99.6%), 1 marked clerk slip (`E3_vil` `т.` -> `[с]`), 0.0% unmarked.
- **Statistical control:** `control.py` evaluates `[2, 7, 11, 17]` across all 25 legible spans (232 letters) against 5,000 random period-4 keys (`0..31`) on a disjoint Ukrainian bigram LM (`z = 13.42`, `0/5000` exceedances).
