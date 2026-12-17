# 15 March 1865, Richard Taylor to Robert E. Lee at Richmond

[National Archives, RG 109, ch. II, vol. 196, frame 0068, p. 131, right](https://catalog.archives.gov/medialive/22/4850/45485022/content/dc-metro/rg-109/596501-confederate-record-books/chapter-02-volume-196/chapter-2-volume-196-0068.jpg). Original 7731 × 5683. The upper version is crossed out with a large X. The lower version has the approval line. No assertion that either was delivered.

## Reading of the lower copy

Meridian, March 15th 1865. Genl. R. E. Lee, Richmond, Va.

Enemy with some thirty thousand troops and large fleet still threatens Mobile. Everything is prepared for his reception. GARRISON FULL TEN thousand with from FOUR TO SIX MONTHS SUPPLIES of all kinds. My cavalry is being rapidly collected and reorganized. Will soon have SEVEN THOUSAND ready to move whenever needed. Scouts report Fourth Army Corps with large force of cavalry under Genl. Geo. H. Thomas still on Tenn. River near Huntsville and Florence.

R. Taylor, Lieut. Genl. Approved W. F. B. Jr., A.A.G.

Taylor describes the defense of Mobile. The first “thousand” is clear and the second is enciphered. The seven thousand are prospective. These figures are the letter's claims. Capitals indicate deciphered text, with editorial word spacing and punctuation.

## Transcription of lower copy, box (4340,2300)–(7270,4520)

    Meridian March 15th 1865
    Genl. R E Lee
    Richmond Va
    Enemy with some thirty thousand
    troops and large fleet still threatens Mobile - Every-
    thing is prepared for his reception -
    IODVZWHE - NVFEBSA - thousand with from
    - HCGV - KSLZFNIGBVF - UIBTCMXJ - of all
    kinds. My Cavalry is being rapidly col-
    -lected and reorganized. Will soon have - AFPX
    VHUQIEEEH - ready to move whenever needed -
    Scouts report Fourth Army Corps with large force
    of Cavalry under Genl. Geo. H. Thomas still on Tenn
    river near Huntsville and Florence
    R. Taylor
    Lieut Genl
    Appd W F B Jr AAG

## Transcription and reading of cancelled copy, box (4300,291)–(7280,2230)

    Meridian March 15th 1865
    Genl Robert E Lee
    Richmond Va
    Enemy with some thirty thousand
    troops and large fleet still threatens Mobile - Every-
    -thing prepared for his reception - IODVZWHE - NVF
    EBSA - with arms - HCGV - KSLZFNIGBVF -
    - UIBTCMXJ - of all kinds
    Fourth Army Corps
    with large Cavalry force still reported on Tenn-
    -essee River near Huntsville and Florence under
    command of Genl. Geo. H. Thomas
    R. Taylor
    Lieut Genl

Enemy with some thirty thousand troops and large fleet still threatens Mobile. Everything prepared for his reception. GARRISON FULL TEN [unit absent] with arms FOUR TO SIX MONTHS SUPPLIES of all kinds. Fourth Army Corps with large cavalry force still reported on Tennessee River near Huntsville and Florence under command of Genl. Geo. H. Thomas.

The upper version breaks NVF / EBSA across lines and omits the clear “thousand” that supplies the unit below. It has “with arms” where the lower version has “thousand with from”. The same cipher continues despite the change in clear words. The cavalry estimate appears only in the uncancelled version. Treat the shared passage as a repeated copy, not independent evidence of a second use of the key.

## How to check

Use ordinary Vigenère subtraction with COME RETRIBUTION, A=0. Advance only for cipher letters. The only change from the first lower-copy letter choices was the E/F distinction at sign 11. The first pass NVEEBSA gives FUKLTEN. In the enlarged lower group at (5240,3150)–(5830,3350), the first of the two similar capitals lacks the lower-right tick on the second. The upper line's final sign at (6900,965)–(7270,1110) also lacks that tick. I read NVFEBSA in both, consistent with the distinction already described for this style of capitals. I inspected these shapes after trying the key. This is a single aided reading, awaiting independent review.

| Offset | Cipher | Direct output |
|---:|---|---|
| 0 | IODVZWHE | GARRISON |
| 8 | NVF / EBSA | FUL / LTEN |
| 15 | HCGV | FOUR |
| 19 | KSLZFNIGBVF | TOSIXMONTHS |
| 30 | UIBTCMXJ | SUPPLIES |
| 38 | AFPX | SEVE |
| 42 | VHUQIEEEH | NTHOUSAND |

Run lee.py to check both streams by subtraction and re-encryption. All 51 letters of the adopted lower copy match at phase zero. The first 38 match the upper copy. No gaps, phase adjustments or supplied cipher letters. I found no exact prior text in the searches in print_search.py or a bounded web search. This does not establish publication priority.
