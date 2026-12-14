# Archive checks for the first revised batch

The batch adds 1,000 open catalogue records. Of these, 568 were checked from scans, 34 from facsimiles and 59 from transcriptions. The remaining 339 are **archive only** under the catalogue convention. No reading was identified in the searches recorded for each entry. This is a research status, not proof that a reading does not exist. Eight further leads are outside the open count.

## Archive descriptions

[Source locators](locators.tsv) identify the 339 descriptions rechecked against saved finding aids and catalogue records. Each row counts one catalogue target. Some are files or related groups. Neither the number of individual ciphertexts nor the absence of manuscript annotations can be inferred from a file description. Inspect the originals, check keys and cross-reference copies before attempting a solution.

* Discovery references identify the record and covering dates. The Kenyon dates were checked against all 41 titles. For 8506 the locator is the first description of the group.
* The Mitchell references give British Library volume, item and folio, then year. The item and cipher wording were checked within the corresponding folio description. Other library references identify the catalogue record. Check the shelfmark column for narrower citations.
* For Internet Archive OCR, a fraction gives the occurrence of the first quotation among matching strings in that volume. “unique” means a single occurrence. OCR can change between releases. Follow the cited item, date and folio if the occurrence moves.
* Latvian locators give the storage unit and date range matched by archive ID. French and Mexican inventory pages use the PDF pagination.
* To check a description digest, take each curly double quoted extract in vetting.seen.cipher in order. Decode HTML entities, lowercase, normalize to Unicode NFD, retain only alphanumeric characters and join the extracts with a single LF. Hash the UTF-8 bytes with SHA-256. This identifies the checked wording, not a manuscript or the entire source page.

## WWI cross-check, 13 December 2026

For 40 entries, including date ranges spanning the war, compare the [archive breakdown](https://www.ww1ciphers.com/messages/archive), [message families](https://www.ww1ciphers.com/messages) and [sitemap](https://www.ww1ciphers.com/sitemap.xml) of the WWI Cipher Repository. The saved sitemap contained 5,943 distinct message paths including variants. Paths are not a count of distinct messages. The checks cover identifiers and finding aids, not a full-text comparison of every intercept.

The [Soviet transposition series](https://www.ww1ciphers.com/messages/soviet-transposition) includes German Communist traffic and Moscow–Berlin radiograms. The [unidentified Soviet group](https://www.ww1ciphers.com/collection/unidentified-soviet) includes Berlin in 1918 and telegrams from 1922–23. The [unidentified Japanese group](https://www.ww1ciphers.com/collection/unidentified-japanese) concerns the London naval attaché in 1915. The per-entry searches record the limits of the comparison.
