# India sweep (31 Dec 2026)

By Claude Code. No new unread text found; one line written backwards in a Poona manuscript was turned round (see "Scribes' notes written backwards"). The key tables of the Indian scribal ciphers were collected, and lead 2903 was tested against them; it stays unread.

## Lead 2903: Cambridge, Add. 2255, f. 19v (samvat 1650, 1593/94)

Seen: the whole page and a crop at the server's largest size (images.lib.cam.ac.uk, page image 40). After "kalyāṇam astuḥ" and before "laṣitaṃ" stand 12 signs with dividers:

`A B C || D E F | C X B B' | T A` laṣitaṃ

A = a cup with a middle stroke and a hooked stem; B = like ४, open at the top (B' differs slightly); C = a stem with a loop at lower right; D and E = small cups with a heavy left side; F = like m; X = a cross; T = an upside-down T.

- **Not ordinary numerals.** Only B has the form of a Devanagari digit (४).
- **Compared by eye** with twelve Indian scripts (Brahmi, Grantha, Kaithi, Khojki, Khudawadi, Mahajani, Modi, Multani, Nandinagari, Sharada, Siddham, Takri; Noto fonts). None fits as a whole. Brahmi *ya, ma, na* resemble A, B, T, but the other signs do not follow, and nothing readable comes out. A resemblance, not a reading.
- **Mūladevīya, Kauṭilīya, Sahadevī and Dātāsī** exchange ordinary letters. They do not give new sign shapes, so they do not apply as they stand.
- **Aṅkapallavī** (three digits a syllable): 12 signs would be four syllables, but the dividers cut 3, 3, 4, 2. With the dividers ignored, 2,592 digit assignments fit and give 2,592 different readings (`scripts/add2255_pallavi.py`). Twelve signs cannot decide it.
- What would settle it: Minkowski's two articles (below), Balbir's 2017 chapter on the Cambridge Jain manuscripts (De Gruyter; not reachable), or a second text in the same signs.

## Literature

- C. Minkowski, "An Omen Reader and a Cypher in Vedic Manuscripts", *Vāman Śāstrī Bhāgavat Felicitation Volume*, ed. S. Bhate, Poona 1994, 122-127. This is very probably the predecessor asked for.
- C. Minkowski, "More Notes on the Cipher in Sanskrit Manuscripts", *Berliner Indologische Studien* 11/12 (1998), 159-171.
- Both are known here only from the author's bibliography (Brill, in a search result). No text and no key was found online.

## Key tables

1. **Kauṭilīya** (Yaśodhara on Kāmasūtra 1.3, Chaukhamba 1929, pp. 34-35, OCR): the consonants from *ka* are exchanged with those from *da* to *kṣa*, short with long vowels, anusvāra with visarga. Satyendra calls it Cāṇakyī.
2. **Mūladevīya** (same page): a-k, kh-g, gh-ṅ, c-ṭ, ñ-ṇ, t-p, n-m, y-ś, r-ṣ, l-s; the rest unchanged. The Mysore table in the 2 December sweep adds more pairs.
3. **Gūḍhalekhya** (verse in Yaśodhara; explained by Satyendra p. 204): a class number, then the place in the class. 9 (*graha*) = a i u ṛ ḷ e ai o au; 2 (*nayana*) = the mark for a long vowel; 8 (*vasu*) = k kh g gh ṅ c ch j; 6 (*ṣaḍānana*) = jh ñ ṭ ṭh ḍ ḍh; *sāgara* = ṇ t th d dh n p; 7 (*muni*) = ph b bh m y r l; *jvalanāṅga* = v ś ṣ s h; then visarga and anusvāra. The numbers for *sāgara* and *jvalanāṅga* are uncertain in the OCR.
4. **Aṅkapallavī** (Satyendra p. 204): three digits a syllable: class (1 vowels, 2 k, 3 c, 4 ṭ, 5 t, 6 p, 7 y r l v, 8 ś ṣ s h), letter, vowel. **Śūnyapallavī** and **rekhāpallavī** do the same with light and heavy circles, or with strokes.
5. **Dātāsī** (Satyendra p. 205): 32 consonants replaced in the order of a memorised verse. "dātā dhaṇa kosa bhāva, bālā maha khaga ghaṭā / āśā pīṭha jaḍhe paṇḍe, caya riccha thana jhaphā" (OCR, doubtful in places). Vowels stay.
6. **Sahadevī** (Satyendra p. 205): a-p, ph-b, bh-m, k-c, kh-ch, g-j, gh-jh(?), ṅ-ñ(?), ṭ-t, ṭh-th, ḍ-d, ḍh-dh, ṇ-n, h-y, ś-v, r-s, l-kṣ(?). Queried pairs are my repair of the OCR.
7. **Bhūtamudrā** (Yaśodhara, p. 34): finger signs for class, letter and vowel.

Satyendra = *Pāṇḍulipi-vijñāna* (1978), archive.org `wg1156`, pp. 203-205. All tables were read from OCR; the page images were not seen, because iiif.archive.org closed (403) during the work.

## Catalogues searched (OCR, archive.org)

Terms: cipher, cypher, cryptic, crypto-, secret, undeciphered, pallav-; in German Geheim-, Chiff-, unklar, Ziffern; in Hindi गुप्त, गूढ, अंकपल्ल-, मूलदेव-, संकेत.

| Work | Item | Result |
| --- | --- | --- |
| Punyavijaya, Cambay palm leaves I-II | `in.ernet.dli.2015.495233`, `...325555` | 0 |
| Dalal, Jesalmere (1923) | `DalalCatalogueOfManuscriptsAtJesalmere1923` | 0 |
| Dalal and Gandhi, Pattan I (1937) | `in.ernet.dli.2015.367307` | 0 |
| Weber, Berlin I and II 1-3 | `10501328bsb`, `10800015bsb`, `diehandschriften0501-0503preu` | no cipher; "unklar" often, always for damaged or doubtful plain text |
| Peterson, reports 1, 3, 5, 6 | `india.history.resource.78778`, `...78779`, `...78248`, `b30094070` | no cipher |
| Ojha, Prācīn Lipimālā (1918) | `in.ernet.dli.2015.350200` | no cipher tables |

The OCR is poor in Devanagari, so a zero is weak where the note would be in Sanskrit or Gujarati. English and German descriptions are readable.

## Bodleian images

The image server answers. `scripts/bod_sheets.py` took the last two pages of all 62 books in the collection "Sanskrit manuscripts (Clay)", looked at by eye at small size. About half showed only blank endleaves, a drawing or a binding, so their colophons were **not** seen. The rest (among them Ind. Inst. Sansk. 30, 38, 42, 45, 46, 53, 109 and 113, mostly Jain, 16th-19th c.) show ordinary script and no cipher signs. In Ind. Inst. Sansk. 109 (1596) f. 116 a line of the colophon is blacked out: a deletion, not a cipher. A short note in odd signs could be missed at this size.

A second pass (`scripts/bod_written.py`, the last three pages that are not binding or endleaf) reached the written pages of most of the others: Devanagari, Sharada, Bengali, Telugu or Kannada, Nepalese, Tibetan and Mongolian, all
ordinary script. A slip in MS. Sansk. c. 34 (f. 114r) is a pen trial of the digits 1 to 10. A third pass took the last 60 images of the
eleven left over (Mill 111 and 112; Sansk. a. 1, b. 28, c. 32, c. 34, c. 37, d. 22, d. 76, d. 88, d. 346) and so reached the end of the writing in each: Devanagari, incised palm leaf in southern scripts, and white Nepalese script
on black leaves, with ordinary closing lines. C. 37 is an English version of Shakuntala. The palm leaves were seen small, with the last written ones enlarged; none was read through. No cipher.

**Poona (BORI) descriptive catalogues**, 44 scans on archive.org: vols. XIII 1-2, XIV, XVI 1, XVII 1-4, XVIII 1, XIX 1 and the old vol. I (1916) have readable English and were searched for the same terms: notes on damage and bad
handwriting only. The other 27 scans (I 2-3, II, III, IV, VII, IX, XII, XIII 3, XVI 2,
XVII 5, XIX 2 among them) were scanned as if in Devanagari, so their English was read again here from the page images (12,148 pages, tesseract) and searched for the same terms. Damage, bad handwriting, word-numerals and mystic
syllables, and one real find, below. The archive's own Sanskrit text of these scans has only a poet Mūladeva (XIII 1) and the plant sahadevī (XVI 2) for the words for secret writing (मूलदेव, पल्लवी, गूढलेख and others).

### Scribes' notes written backwards

Two colophons turn a line round syllable by syllable. This is the simplest hiding there is; neither is an open cipher.

| Manuscript | As written (catalogue print) | Turned round | Known? |
|---|---|---|---|
| Poona 303 of 1884-87, *Gāyatrī-Vasiṣṭhakalpa*, Śaka 1685 (1763/64), f. 33v; cat. XVI 2 no. 129, p. 149 | तंखिलि नणेयराना कमनापरोकडेखां | खांडेकरोपनामकनारायणेन लिखितं, "written by Nārāyaṇa, surnamed Khāṇḍekar" | yes, the catalogue explains it |
| Poona 62 of 1884-87, *Somapaddhati* of Nārāyaṇa, "old", f. 66v; cat. IV 1 no. 432, p. 397 | दंइस्यणयरानाकंस्तपुस्यख्यल्लाल | लल्लाख्यस्य पुस्तकं नारायणस्य इदं, "this is the book of Nārāyaṇa, called Lalla" | printed without a word of explanation; **turned round here** |

- **Check on the second:** the verse right after it, in plain Sanskrit, names the author as Nārāyaṇa, son of Hari, called Lalla, a Chitpavan (चित्तपावनज्ञातिस्थो लल्लाख्यहरिसूनुना नारायणेन). Both names come out of the turned line.
  The words after it, श्रीनमः गुरवे नयस्म्य, are not explained: the last one gives no word either way round. Read from the print, not from the manuscript. One web search found no earlier notice of the line.
- **Search for more:** the page images of 40 of the 43 scans were read again in Sanskrit (17,430 pages) and searched for common colophon words turned round (`scripts/reversed.py`, then with looser spelling, `--loose`). Only these two came up. The machine misread
  the first of them (तखिदि), so it was found only with the loose spelling: other cases can have been missed. Volumes I (1916), XVII 2 and XVII 3 could not be downloaded for this and were searched in their English text only.

## Second pass over catalogues

Peterson's reports 2 to 5 and the detailed report, *Jinaratnakoṣa* I (two scans), and 14 volumes of the *Notices of Sanskrit MSS.* (Mitra and Haraprasad Shastri),
searched in OCR for the English terms above and for the Hindi ones. No note on a cipher. A few hits only: numerals that a cataloguer could not read, and Mūladeva as an author
or a story hero. The first series vols. 1-10 are covered but for vol. 6 (read in a rough scan); the second series only in vols. 1, 2, 4 and 11 where the file opened.

## Left

- Lines written backwards are easy to search for: the same search on other Sanskrit catalogues that print colophons (Tanjore, Madras, India Office, Nepal) would very likely give more. Trivial to read, so of interest for the custom, not as ciphers.
- The Sanskrit of Poona volumes I (1916), XVII 2 and XVII 3, for the same search.
- Not found on archive.org under the words tried: Punyavijaya's *Bhāratīya Jain Śramaṇa Saṃskṛti ane Lekhanakaḷā*, Kapadia, his new Jaisalmer catalogue.
- Closed or not allowed: cudl.lib.cam.ac.uk (403; its image server still answered), iiif.archive.org (403), jainqq.org, jainpedia.org (Balbir's British Library catalogue), library.oapen.org, jainworld.jainworld.com; degruyterbrill.com answered 405.
