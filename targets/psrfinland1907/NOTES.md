# psrfinland1907: contacts of the Socialist Revolutionary Party in the garrisons of Finland, 15 December 1907

Status: read in part (50 of 62 words, 80.6%). Eleven words have a slip of the writer, and one struck line cannot be read.
Key recovered from ciphertext-only by Lance Skarada (issue #4631, 28 December 2026), CC BY 4.0. Catalogue 11850.

[Transcription](transcription.txt) · [key](key.tsv) · [output of the key](decryption.txt) · [Russian](reading.md) · [English](translation.md) · [words](words.tsv) · [script](decode.py)

## The strip

International Institute of Social History (IISG), Amsterdam, Partija Socialistov-Revoljucionerov Archives, ARCH01038, inv. 743, [images 111-113](https://hdl.handle.net/10622/ARCH01038.743): one folded strip, written on both sides. Image 112 is the front again, turned. No image is included here.

It is a list of contacts: the mountain artillery and the orderlies, two regiments with their companies, then people in Tusby, Åbo and Tavastehus, and two addresses that may be in Helsingfors. Some names have the note "very good" in clear. There are passwords: "from Alandarola" and "from Yevgeny". A clear note says who has the key: "Ключъ у Гр. Вас. (кн. Тюра) или въ Петр."

## The key

A fraction stands for one letter. The numerator is the letter of the keyword **ЕЛИЗАВЕТА**. The denominator counts from that letter, which is 1, in an alphabet of 28 letters: а б в г д е ж з и к л м н о п р с т у ф х ц ч ш щ ы ю я. So 9/16 is the 16th letter from *а*, *р*. The count does not start again after *я*.

- Row 8 (*т*) is not used on the strip, so this letter of the keyword is inferred.
- In rows 1, 2, 3, 4 and 6 the largest denominator is exactly the last one possible (23, 18, 20, 21, 26). No fraction of the 402 goes past the end.

## Test

- We wrote our own script (`decode.py`). It gives the finder's text for all 402 fractions (127 different). Brice Dudout's review of the issue did the same.
- One keyword of nine letters gives Russian words (*ординарцы*, *сапожник*, *пароль*), Russian surnames and three towns of Finland, and fits the clear words around them.
- By the finder, not repeated: 200 random keywords and 200 random alphabets, scored with a Russian letter model, all stay far below the reading (z = 13 and 16).

## Doubts in the reading

- **The surnames have no outside check.** A wrong fraction in a name would not show.
- *Машкирева*, *Евгения*: the lines are *машки / рева - от - евге / ния*. The issue read *Mashki[n]*, *Reva* and *Evgeny*. The review joins the first two over the line end, as the last two are joined.
- *Ратушская* is taken as the Town Hall Street of Tavastehus, because *ул.* follows. *Магаз.* is taken as "shop" (of Lindevan); the finder took it as the name of a street.
- *Лахтинало* and *Манди* may be names or places.
- *Аландарола* may be a slip for *Аландарова*.
- "Finland Rifle Regiments" for the regiments is an inference of the finder.

## What was checked

The fractions were not compared with the scans in the review. No person has checked the copy or the reading. The finder's bundle: https://github.com/lskarada/code-breaking/tree/v2026.12.28-sr-11850/publications/sr_finland_11850_1907

## Transcription doubts

- none marked by the contributor; the copy was made once.

## Prior work

None found. Our catalogue check of 21 December 2026 found nothing on this strip. The finder's search of the literature was broken off for one source (Zenodo).

## Remaining gaps

- *на[я]*, *арт[и]ллер.*, *Алексее[в]*, *роты* (twice), *Мышен[ин]ский*, *полк[а]*, *Або*, *Алекс[а]н...*, *Елиз[а]ветинская*, *линия* - blocker: no-key-material; the key gives another letter, or a letter is missing, and no second copy is known
- one line under *Манди*, about five fractions - blocker: illegible; struck out heavily

## Escalation

- [x] siblings: srslips1907, psrarmylist1907, psrnotebook1907, psrletter1908, psrodessa1912 and psrtransport1911 have other systems. Catalogue 11848 has numerators up to 20, so this keyword cannot read it.
- [x] clear-pages: the clear garrison lists of the same folder (images 119-127) were named by the finder; the names were not compared
- [x] known-keys: the whole key is known
- [x] print: no reading found
- [x] key-rebuild: the whole keyword found
- [x] retry: the finder states that the slips stand on the scans as copied; the review did not look again
