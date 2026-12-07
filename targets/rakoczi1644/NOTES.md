# George I Rákóczi to Queen Christina of Sweden, Sárospatak, 22 February 1644 (catalogue 4022)

Status: read (with minor scribal-slip restorations and one 2-word unresolved phrase, verified independently by a blind second reader).

Contributed by **minimumnz** (https://github.com/minimumnz), 7 December 2026; primary transcription and decryption by Gemini, independently blind-verified on fresh manuscript strips + codebook pages by OpenAI Codex (`gpt-6.2-astra`, see `VERIFY.md`). No human palaeographer checked the text.

## Document and images

- **Archive**: Riksarkivet (Sweden), Diplomatica Transsylvanica, SE/RA/2119/2119.5/4, item 3.
- **Scans**: Public Riksarkivet IIIF scans (no image files committed here; public domain / open IIIF):
  - Cipher text: <https://sok.riksarkivet.se/bildvisning/R0003533_00008> (`R0003533_00008` right, 24 physical lines containing cipher).
  - Dateline and signature: <https://sok.riksarkivet.se/bildvisning/R0003533_00009> (`R0003533_00009` left: *Datum in Arce nra Sarospatak, die 22. Februar. Anno Dni 1644*, signed *G. Rakocy m.p.*).
- **Key source**: Surviving Swedish–Transylvanian Latin nomenclator facsimile on Wikimedia Commons: <https://commons.wikimedia.org/wiki/File:Racozy-Chiffer-Transsylvanica.pdf> (public domain; alphabet table on p. 14 right, nomenclator vocabulary on pp. 2–10 and 13–14).

## Cipher system and key

A 24-letter Latin homophonic substitution (`a–z` omitting `j, v`) combined with a sequential alphabetical nomenclator (`115–1995`). On p. 14 right of `Racozy-Chiffer-Transsylvanica.pdf`, every letter has five homophones: three two-digit numbers in arithmetic progression (`+8`), one reverse-alphabet capital letter (`Z→a ... A→z`), and one graphic symbol (`θ=a`, `♁=u`, `♀=n`, `π=m`, `λ=e`, `§=s`, etc.). Nomenclator words carry superscript Latin case/tense endings (`943^to`, `813^em`, `1916^ibus`). Plain numeric quantities (`136000`, `3000`) appear inline with overbars.

`python decode.py` reads `key.tsv` and `transcription_f08.txt` and deterministically writes the unedited mechanical output to `decryption_f08.txt`.

## Summary and historical significance

Written from Sárospatak at the exact opening of George I Rákóczi's 1644 campaign in the Thirty Years' War:
1. Rákóczi announces he has entered Upper Hungary against the Habsburg Emperor (*contra Imperatorem Romanorum*) and brought the entire Trans-Tisza province (*universa provincia ultra Tibiscana*) under his control without shedding a drop of blood, save for a single fortress, and will now press further.
2. Noting that the Swedish General (Lennart Torstensson) is fighting in more distant kingdoms (the Torstenson War against Denmark, which broke out in Dec 1643–Jan 1644) while the Emperor is raising a substantial force against Transylvania, Rákóczi urgently requests Queen Christina to fulfill the treaty terms—specifically dispatching **136,000 imperial thalers** (*136000 imperialibus*) and **3,000 infantry** (*3000 peditibus*).
3. Crucially, learning that the allies are already deliberating on a general peace (*de tractanda et concludenda universali pace*, the early Westphalian negotiations), Rákóczi presses Sweden to recognize Transylvania as a full confederate under the plenipotentiary letters (*literae plenipotentiales*, code `1954`) so that **the free exercise of religion may be restored** (*ut liberum religionis exercitium restituatur*) and Transylvania may **by no means be excluded** from the settlement (*nosque illinc exclusi minime habeamur*).

## Transcription doubts

- `694^u` (L05) - read: `[?exercitu]` (codebook `694` = *felicitas*); checked: image, decode, blind Codex; likely scribal transposition or neighboring code slip for *exercitu*.
- `199^ros` (L06) - read: `[?processuros]` (codebook `199` = *anxietas*); checked: image, decode, blind Codex; future participle paralleling *gesturos*, exact verb uncertain.
- `1037^e` (L15) - read: `[?mediatione]` (codebook `1037` = *medicamentum*); checked: image, decode, blind Codex; conjectural restoration from context before *eiusdem*.
- `1554^ti` (L17) - read: *suscepti* (`1554` = *suscipere*); checked: enlarged strip 2, decode; blind Codex read `1154^ri` (*nutare*), enlarged crop shows `1554^ti`, giving exact Latin *belli iam suscepti continuationem*.
- `439^ito 1562^ore` (L17) - read: `[?debito] [?tempore]` (`439` = *debilitare* next to `438` = *debere*; `1562` = *tempestas* near `1564` = *tempus*); checked: image, decode, blind Codex; classic ±1/±2 codebook-line slip.
- `26` in `imperi{+a}libus` (L19) - read: *imperialibus* (`26` = `t` in regular series); checked: p. 14 right; the third numeral under `A` on p. 14 visually resembles `26` instead of `28`, explaining the clerk's choice.
- `V 24 12 36 65 45 24 16 70 theta D 73 eight` (L20–L21) - read: `[... 2]` (decodes literally `enabsenniawsd`); checked: image, decode, blind Codex; partly resembles *in absentia*, ending unresolved.
- `1994` (L27) - read: `[?pacem]` (codebook `1994` = *November*; `1944` = *pacem tractare*); checked: image, decode, blind Codex; likely scribal slip `1994` for `1944` echoing L22–23 *universali pace*.
- `12 / 47 / crossbox / oval` single-letter slips (L24, L28) - read: `dili{+g}ente{+r} req{+u}irimus`, `{+u}t`; checked: image, decode, blind Codex; single-character scribal slips in unambiguous Latin words.

## Remaining gaps

- Two-word phrase at L20–L21 (`enabsenniawsd` after *defectum aliquem*) remains unread.
- Four codebook-number slips (`694^u`, `199^ros`, `1037^e`, `1994`) are restored from context and marked `[?word]`.
- Ágoston Ötvös's 1848 cipher edition was not available online; earlier vetting checked Szilágyi (1873) and Wibling (1892) with no match for 22 February 1644.
