# Karakhan to Kopp, SALAMBO 8550

Status: in progress

The proposal is a provisional key recovery for catalogue [6862](https://cyphersolver.com/solve/6862.html). A Russian text in Latin letters emerges under a ragged 19-column transposition. The [article](WRITEUP.md) and [editorial readings](evidence/reading-notes.md) explain the proposed request about an urgent payment.

## Witness

The Central Military Archive of the Military Historical Bureau in Warsaw preserves the Polish interception copy in I.301.8.660 part 6, folio 811, PDF page 111. The Moscow heading directs it to Kopp at Lützowufer 1, Berlin. The radio number appears to be 334. The wrapper mentions no. 456 of 8 November. The group spoken after SALAMBO is repeated as 82250 at the close with the date 12 November 1920, number 8550 and signature karahan. The Toruń form gives a receipt date of 13 November. The last three digits of 82250 agree with the 250 positions on eight lines. [Source and checksum](sources.tsv)

## Transcription doubts

Both readers see ODXBI where the catalogue search string has OAXBI. The [fitted pass](evidence/fit.rows) and [blind pass](evidence/cold.rows) agree at 240 of 246 jointly legible positions. Both reserve a slot for the dot in DIPR? and the overwritten sign in GT?IX. The blind pass also leaves wire positions 15 and 232 open. All six differing readings and four masked positions are listed with [both coordinates](evidence/comparison.tsv) and [image observations](evidence/ink-disposition.tsv).

Positions 30 and 162 illustrate why both readings matter. Taking R at the first and V at the second would give SHVEICARIIA, consistent with Switzerland. This combines later visual preferences. The [fit](decryption.txt) and [blind projection](evidence/cold.projection.txt) preserve the two independent strings. The amount and personal names remain conjectural.

## Remaining gaps

- The initial or abbreviation at the opening, the surname in Davos and RFPERS remain uncertain. The extra GO near the urgent instruction and OO in the final clause are open. A copy of the referenced message 456 or a reply might clarify the recipient and amount.
- The same order has yet to be confirmed on a distinct message. The adjacent dispatch 8557 uses a different rank. The search conditions and limits are in [RECOVERY.md](RECOVERY.md).

## Attribution

Polish intercept staff made the copy. Daniel Bourdeau’s catalogue records the wire and its prior-art check, which found no exact plaintext. Andrew Beling directed the work with AI agents. GPT-6.3 Astra (high) coordinated the work, transcribed the first tape and recovered the proposed order. GPT-6.2 Sol (high) supplied the separate image transcription, collation and language review. The [model inputs](recovery/source-hashes.txt) include tttzqw’s Stomoniakov work with Gemini 4 Carbon, Craig Vander Galien’s editions of dispatches 6208, 6644 and 6645 and the other credited radiogram readings. They supplied language evidence. No clear copy of this message was used.

## Readings on ww1ciphers.com, from George Lasry's requests of 2 January 2027

His records are copied into [ww1ciphers_lasry.md](ww1ciphers_lasry.md) with their credit lines. Measure: `research/ww1ciphers_lasry_2027-01-02/measure27.py`.

- [Karakhan, Moscow, to Kopp, Berlin, 12 November 1920](https://www.ww1ciphers.com/m/2747). State raised from "decoded, not read" to "read in part": our own key gives 27 of the 43 words letter for letter ([ww1ciphers_6862.md](ww1ciphers_6862.md)).
