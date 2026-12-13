# Prior art: key B of the Ankara embassy cipher, Moscow 1921 (CAW I.301.8.658)

Searches of 11 and 12 December 2026. Result in short: **no earlier decipherment of these intercepts, no key and no
description of the cipher was found. The clear text of the report is in print**, in modernised Turkish, in two places
(below). What this folder adds is the key recovered from the Polish intercepts, the cipher system, the identification
of the sheets (catalogue 7003 and four uncatalogued sheets) as parts of one report, the Ottoman wording as
enciphered, and the dates on which Polish radio intelligence copied the traffic.

`prior_solution.exists` is `in print` for the text. For the cipher it would become "unpublished prior" if British
decrypts of the same traffic (GC&CS, The National Archives HW 12, not online) or Turkish working copies turned up:
the British were reading Ankara traffic in 1921 (below), and the Foreign Ministry in Ankara deciphered the embassy's
telegrams with its own copy of the key. No claim is made to a first break by anyone at the time.

## The clear text in print (found after the decipherment)

1. **Ali Fuat Cebesoy, *Moskova Hâtıraları*** (Istanbul 1955; editions of 1982 and 2002) prints the report on the
   talks with Chicherin and Stalin of 22-24 February 1921 in modernised Turkish. Reached only through Google Books
   snippets (keyless volume feed); five passages of the decipherment agree with snippets sentence by sentence:

   | Decoded Ottoman (key B) | Snippet (modernised Turkish) | Volume |
   |---|---|---|
   | كومرویی تخلیه ... شومندوفر مالزمهٔ متحركه[سـ]ـنك [نقصا]نندن ... بر ضرورت قطعیه اولدیغنی بیلدیردك | "... Gümrü'yü boşaltacağımızı, ordunun bulunduğu mahallerden iaşesinin şimendifer müteharrik malzemesinin noksanından ileri geldiğini ve bunun kat'î bir zaruret olduğunu söyledik." | s44a6WIMXeUC (dated 2017 by the feed; OCR "başaltacağımızı") |
   | سؤاللرینه جواب ویرمش اولمق ایچون سویله‌نلدیكنی و ... ارمنی معاهده‌سندن قونوشلمش اولمدیغنی علاوه ایتدك | "... suallerine cevap vermiş olmak mahiyetinden ileri geçemeyeceğini, Ermeni muahedesinin tekrar bahis mevzuu olmadığını ilave ettik." | hjTWAAAAMAAJ (1982), p. 179 |
   | اتفاق یاپامایز زیرا انكلیزلرله معاهدهٔ تجاریه یاپاجغز. بوندن مقصد ... رقابتنی ... و بونلرك اتفاقنی پارچالامق | "... muahedesi yapacağız. Bundan maksat, ticaret muahedesi aleyhinde bulunan Fransa ile bu muahedenin taraftarı İngiltere'nin ve netice itibarıyla Amerika'nın rekabetini tevlit etmek ve bunların bizlere karşı olan ittifakını parçalamaktır. Fakat asıl ..." | iNk6AQAAIAAJ (1955) and the 1982 and 2017 volumes |
   | ستالینك بو قطعی و شایان ممنونیت بیاناتی اوزرینه دون كیجه ینه چیچرینله كوروشدك | "Yoldaş Stalin'in bu kat'i ve şayanı memnuniyet beyanatından sonra kendisine veda ettik. Çiçerin ..." | 1982, p. 182 |
   | شرق مسلمان حكومتلری سفیر و هیئتلری طرفندن بر قونفرانس عقدی حقنده‌كی فكریمزی صوردی | "... şark Müslüman hükümetlerinin sefir ve heyetleri tarafından bir konferans akdi ..." | 1982, p. 182 |

   The fourth comparison shares framing only (the print says they took leave of Stalin, then breaks off); the first
   and third are the strongest. The sentence about "eating up the Armenians" (B-0330) was not found in the snippets
   searched; whether it is printed is not known. The memoir dates the night with Stalin to 22/23 February ("Stalin,
   bizi 22/23 Şubat gecesi kabul etmişti"); the cipher text says "yesterday".
2. **Çiğdem Aslan and Mustafa Toker (eds.), *Ali Fuat Paşa'nın Moskova Büyükelçiliği Dönemi Yazışmaları*** (2 vols,
   Ankara: Ankara Üniversitesi Türk İnkılâp Tarihi Enstitüsü, 2015), vol. I pp. 18-20, document 3: Ali Fuat's cipher
   telegram of 24 February 1921 to the Foreign Ministry and the Eastern Front command, printed from the Ankara copies.
   Known here only from Çağdaş Taylan Salın's Istanbul University thesis (2020,
   <https://nek.istanbul.edu.tr/ekos/TEZ/ET001948.pdf>, pp. 107-110 and notes 13-15), which paraphrases and quotes it
   and supports parts of B-0325 (the Mdivani letter) and B-0331 that the memoir snippets do not show. Salın's note 15
   says the Foreign Ministry deciphered this telegram only "pek müşkilatla" (with great difficulty) and answered on 16
   March; the edition itself was not reached. Three bracketed restorations of the readings follow Salın's quotations
   (insanca, sözüne, devam; marked as holes).

Neither text was used to recover the key or to read any counted word. Both were found after the decipherment (the
memoir snippets on 11 December, the thesis in the review of the same day).

## Searches for an earlier decipherment, key or description

| Where | What was searched (date) | Result |
|---|---|---|
| Cyphersolver catalogue | entries 6912, 6913, 6915, 7003 and all I.301.8.658 entries (12 Dec, upstream main f1c8b7c27) | 7003 catalogued as "Sevastopol cipher-office radiogram no. 53", language Russian, open; 6915 as Ali Fuad's telegram 285 (key A, not in this folder); no key or reading |
| Cyphersolver targets, PRs, issues | target names; PR and issue search for 7003, 6915, 6912, 6913, Turkish, Fuad, Ottoman, Cebesoy, "Ali Fuat", Angora, "I.301.8.658", Chicherin, "Ankara 1921" (12 Dec) | no target, PR or issue on this traffic; the Chicherin hits are the Soviet intercept targets; the Ottoman targets on main (hpbk1896, hpbk1901, mabeyn1898-1902: palace codebooks of 1896-1902; qusuny1700) are other systems |
| Cyphersolver research | `research/leads.json`; `research/sweep_2026-12-08_scans1000_wbh658_nordic_b/` | 7003 came from this sweep (credited); the other key-B sheets are in no lead |
| GitHub repository search | "Ali Fuad" cipher; Cebesoy cipher; Turkish embassy cipher 1921; Ottoman cipher telegram 1921; cyphersolver 7003; CAW 658 Turkish; Ankara 1921 cipher Moscow; Ottoman letter cipher three-digit (12 Dec) | no repository |
| GitHub code search | digit runs "463 684 129 267", "127 345 265 359 689", "561 589 832 786 561", "935 574 684 127 345"; "I.301.8.658" Turkish; Ali Fuad; Cebesoy (12 Dec) | only the Cyphersolver catalogue pages (docs/solve/6912, 6913, 6915, 7003, the 658 sweep) and the lab's private backup |
| Google Books feed | 41 phrase queries on the decoded wording (11 Dec) and 7 queries on the cipher (12 Dec): "Ali Fuat" şifre anahtarı; Moskova sefareti şifre telgraf 1921; "Ali Fuad" cipher telegrams 1921; Polish intelligence Turkish telegrams 1921; "szyfr turecki" 1921; Ankara hükümeti şifre miftahı; "Turkish cipher" 1921 Angora Moscow | the memoir matches above; on the cipher, one relevant snippet: *The Birth of the Soviet Secret Police* (2023): in 1921 GC&CS "was able to decrypt, at least in part, the telegrams exchanged between Moscow ... Angora" |
| Zenodo | 17 queries (Ali Fuad, Cebesoy, Turkish embassy 1921, I.301.8.658, cyphersolver 7003, Polish Cipher Bureau, szyfr turecki, Chicherin cipher ...) (12 Dec) | nothing |
| Cryptiana (Tomokiyo) | whole index (12 Dec) | nothing on Turkish ciphers of 1919-23 or the Polish bureau of 1920-21 |
| DECODE | Turkish, Ottoman, Turkey, Ankara, "Ali Fuad", Moscow, 1921, Poland, Wojskowe, Arabic, Persian, Kemal (12 Dec) | nothing relevant |
| HCPortal | site and nomenclator pages (12 Dec) | nothing; the research bibliography loads by script (inconclusive) |
| Lasry | Crossref list of his papers (198 items); ww1ciphers.com (Turkey family) (12 Dec) | nothing for 1919-23; ww1ciphers has Ottoman four-figure codes of 1904-18, a different system |
| Literature | Grajek, HistoCrypt 2021 (survey of the CAW collection); Kurat, *Belleten* 48 (1984) 89-94 | Grajek lists Turkish-Soviet traffic in the collection without decipherments; Kurat: Mustafa Kemal's telegram of 1 March 1921 to London was intercepted and deciphered by the British in Istanbul (the system is not described) |
| Web search | Turkish, Polish and English queries on the cipher, the Polish intercepts and GC&CS (11 and 12 Dec) | no description of this cipher |

Not checked: The National Archives HW 12 (not online); the Turkish General Staff archive (ATASE) and the Ankara
Foreign Ministry papers; Aslan and Toker 2015 itself (not online); Nowik's editions of Polish radio-intelligence
documents (2004, 2010); Google Scholar; the full research.hcportal.eu bibliography. No Wayback fetches beyond the
archive's own PDFs.
