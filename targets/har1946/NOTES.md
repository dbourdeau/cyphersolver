# Personnel Report Signed "Har", 4 June 1946 (Catalogue #13072)

**Status: in progress** (read in part: key `[2, 7, 11, 17]` fully recovered; 18 legible cipher spans / 183 cipher letters / 31 cipher words read 100.0% exact; 15 carbon-blurred or overtyped words across the poor carbon copy remain unread as `[...]`, giving 31/46 = 67.4% of cipher words read).

## Document & Source
- **Archive & shelfmark:** Sectoral State Archive of the Security Service of Ukraine (ГДА СБУ), Kyiv, f. 13, spr. 376, vol. 49, doc. 49-091, f. 312.
- **Online scan:** Electronic Archive of the Ukrainian Liberation Movement (`avr.org.ua`), record [6487](https://avr.org.ua/viewDoc/6487) (1 typewritten carbon-copy leaf, faint/smudged in several lines).
- **Date & author:** 4 June 1946 (`Постій, 4.VI.1946 р.`), signed `/-/ ГАР` ("Har"), OUN Security Service personnel report covering four fallen members (1945–1946) and one district transfer.

## Cipher System & Key
- **System:** Period-4 polyalphabetic Caesar shift **`[2, 7, 11, 17]`** over the standard pre-1990 32-letter Ukrainian alphabet (`а б в г д е є ж з и і ї й к л м н о п р с т у ф х ц ч ш щ ю я ь`, without `ґ` and with `ь` at position 31).
- **Phase rule:** The 4-step key runs continuously across multi-word cipher spans (including enciphered `в с.` and `пс.`), with each independent passage starting at a fixed phase `0..3` (`key.tsv`).

## Decrypted Content
- **Entry 1:** `[...] Mykhailo`, born 7 May 1921 in **Ostrivchyk** (Krasne district, Lviv oblast), OUN member since 1941, UPA platoon leader and battalion gendarmerie (1944), from March 1945 co-worker (`співпра[...]`) of the district (`окружного`) [...] **perished** (`згинув`) in Brody district.
- **Entry 2:** `[...] Yaroslav`, pseud. **Oleh**, born 6 July 1925 in **Holohory** (Krasne district), OUN member since 1941, **perished** as **super-district SB officer** (`Згинув надрайоновий СБ`) on 24 December 1945 in Novosilky.
- **Entry 3:** `[...] Stepan`, born 12 September 1926 in **Holohirky** (Krasne district), OUN member since 1943, **perished** (`згинув`) on 9 March 1946 in Liashky Korolivski (Hlyniany district).
- **Entry 4:** **Dmytro Romanyshyn**, born 28 October 1921, OUN member since 1941, **collaborator of the super-district SB cell; perished** (`Співробітник надрайонового звена СБ. Згинув`) in Brody district on 3 February 1946.
- **Transfer:** Transferred from district 25.VIII to district 20.VII: 1. **Chaban to [post of] district SB [referent]** (`Чабан на районового СБ`).

## Transcription doubts
- All 18 transcribed spans (183 letters) were verified against 3x zoomed crops and decode 100.0% mechanically under `[2, 7, 11, 17]`.
- The remaining 15 words (surnames in Entries 1–3, pseudonyms in Entries 1, 3, 4, birthplace in Entry 4, the blurred subtitle, and an overtyped phrase in Entry 3) are heavily smudged or overtyped on the carbon copy; rather than guessing letters, they are left as `[...]` holes.

## Remaining gaps
- **Subtitle (2 words):** Heavily smudged on the carbon copy (`Цихкі днафи`?); cannot be securely transcribed from the online scan (`illegible`).
- **Entry 1 surname, pseudonym, and 4 blurred words in lines 4–5 (6 words):** Carbon ink bleed obscures individual letters of the surname, 4-letter pseudonym, role tail, and Brody-district village (`illegible`).
- **Entry 2 surname (1 word):** 5-letter surname before `Ярослав` is blurred on the scan (`illegible`).
- **Entry 3 surname, pseudonym, and overtyped 2-word phrase in line 2 (4 words):** Heavily overtyped/smudged on the carbon copy (`illegible`).
- **Entry 4 birthplace and pseudonym (2 words):** 5-letter village name and 4-letter pseudonym are blurred (`illegible`).

## Escalation
- A higher-resolution scan or physical inspection of HDA SBU f. 13, spr. 376, vol. 49, f. 312 (or a clearer ribbon copy in another OUN/UPA archive file) is required to resolve the remaining 15 carbon-blurred/overtyped words; the cipher key `[2, 7, 11, 17]` itself is 100% solved and ready to apply mechanically once those letters are legible.

## Verification
- **Replay:** `docs/_replay.py har1946 --check` confirms 183/183 legible cipher letters exact (100.0%), 0.0% unmarked.
- **Statistical control:** `control.py` evaluates `[2, 7, 11, 17]` against 5,000 random period-4 keys (`0..31`) on a disjoint Ukrainian bigram LM (`z >> 5`, `0/5000` exceedances).
