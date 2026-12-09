# Wujing zongyao (武經總要), 1044: the 字驗 code of forty agreed messages, and the Liu Tao's eight secret tallies (陰符)

Status: key source only, from printed treatises; no ciphertext known. Kept under `research/` without a profile (owner's
decision on PR #1147, 2 Dec 2026), with an entry in the key library; a target is opened if a message in either code turns up. Filed so that a future find (a Song or later field
letter carrying a lone character under a seal) can be matched against it.

Contributed by Brice Dudout (Europe chiffrée / Wenmi), 1 Dec 2026. Not in the catalogue. Transcribed by an AI agent
(Claude Opus 5.5, Anthropic) from the online texts named below, under rules set by Brice Dudout: primary editions only,
variants recorded, nothing from memory.

## What this folder holds

Two code lists from Chinese military treatises, in traditional characters with pinyin and an English gloss:

- `ziyan_1044.tsv`: the **字驗 zìyàn** ("character tallies") of the *Wujing zongyao* (武經總要, compiled by 曾公亮
  Zeng Gongliang, 丁度 Ding Du and others, presented in 1044), 前集 juan 15. It lists 40 agreed messages (requests for
  bows, arrows, grain, reinforcements; reports such as "enemy numerous", "besieged", "great victory").
- `yinfu_liutao.tsv`: the eight **陰符 yīnfú** ("secret tallies") of the *Liu Tao* (六韜), chapter 陰符第二十四. Each
  message is carried by the length of a tally, from 1 chi (great victory) down to 3 cun (setback, men lost). The same
  juan 15 of the *Wujing zongyao* quotes this chapter at the head of its section 符契 (tallies).

## The systems

- **字驗 (1044)** is a one-part code of 40 phrases, enciphered through a poem. The general and each detached officer keep
  the same old poem of 40 characters with no character repeated; character n of the poem stands for message n. The
  officer hides that single character in an ordinary letter or document and puts his seal on it. The general answers with
  the same character and his seal to grant the request; a seal with no character means refusal. The treatise fixes the
  list, **not the poem**: the poem is the key proper and was chosen by each pair of correspondents. (A five-character
  regulated poem of eight lines, 五言律詩, has exactly 40 characters.) The text says "略有四十餘條", "some forty-odd
  items", but lists exactly 40.
- **陰符 (Liu Tao)** is a code of eight messages carried by the length of a tally. The chapter also says that a messenger
  who delays, or a person who leaks the meaning, is put to death.
- The next chapter, **陰書 yīnshū** (陰書第二十五), is not a code but a procedure: for complex matters a letter is "joined
  once and split twice, sent three times and known once" (一合而再離，三發而一知). It is cut into three parts carried by
  three messengers, none of whom knows the whole. No table, so no key file.

## Sources and variants

| Code | Witness | URL |
|---|---|---|
| 字驗 | A: 四庫全書 text, 武經總要 前集 卷15 | https://zh.wikisource.org/wiki/武經總要_(四庫全書本)/前集卷15 |
| 字驗 | B: punctuated text, 武經總要 前集 卷十五 (base edition not stated) | https://zh.wikisource.org/wiki/武經總要/前集/卷十五 |
| 陰符 | C: 四庫全書 text, 六韜 卷3 | https://zh.wikisource.org/wiki/六韜_(四庫全書本)/卷3 |
| 陰符 | D: punctuated text, 六韜 (base edition not stated) | https://zh.wikisource.org/wiki/六韜 |
| 陰符 | E: the quotation in 武經總要 前集 卷15, section 符契 (witness A) | as A |

The texts were read on 1 Dec 2026 as raw wikitext (`action=raw`). Variants:

- 字驗:
  - no. 5: 請槍旗 (B) / 請鎗旗 (A), graphic variant;
  - **no. 27: 賊退兵 (B) / 賊退軍 (A)**;
  - no. 35: 戰大捷 (B) / 戰大㨗 (A), graphic variant.
  - In the rule: 若以文牒 (B) / 若依文牒 (A); **臨發時 (B) / 臨時發 (A)**; **即書本字，或亦加印記 (B) / 即書本字回亦加印記 (A)**. In A, the general "writes the character back" (回); in B, he "may also" seal.
- 陰符:
  - no. 2: **破軍擒將 (D, E) / 破軍殺將 (C)**;
  - no. 4: 卻敵 (D) / 郤敵 (C) / 却敵 (E), graphic variants;
  - **no. 5: 警眾 (D, E) / 誓衆 (C)**;
  - **no. 8: 失利亡士 (C, D) / 失士亡利 (E)**.

The 1044 original edition is lost. The texts used here are a Qing manuscript copy (四庫全書, 1780s) and an unnamed
punctuated base. A Ming woodblock edition (for example the 中華再造善本 reprint) has not been collated. That is the main
open check.

## Prior work

The codes are well known in histories of Chinese military communication and of cryptography. A recent scholarly
treatment is Wolfgang Behr, "Ciphering Classical Chinese" (talk, NUS Centre for Quantum Technologies, 5 Feb 2009):
https://zenodo.org/record/1408797/files/Ciphering_Classical_Chinese.pdf. The contribution here is only a checked,
machine-readable transcription with variants, so that the lists can be used as keys.

## Not included: the "反切 code of Qi Jiguang"

Popular accounts credit 戚繼光 Qi Jiguang (16th c.) with a cipher built on two poems: the 15 initials 柳邊求氣低 (or
氣底)… and the finals 春花香秋山開…, with syllables written as numbers. These poems are the mnemonics of the Fuzhou
rime book 《戚參將八音字義便覽》, printed with a second book as 《戚林八音》 (compiled by 晉安, preface 1749). No
primary source found so far describes a military or secret use, and the attribution of the rime book to Qi Jiguang is
doubted (Li Zhuqing, *A study of the "Qī Lín Bāyīn"*, PhD, University of Washington, 1993, p. 12; 羅常培 credits 陳第).
No facsimile of an early edition was found online. M. C. White (*Methodist Quarterly Review* 38, 1856, pp. 352-381)
numbers the 15 initials and 33 finals but prints their characters as images. The poems are therefore **not** given here
as a key. They can be added if a primary source for the cipher use turns up.

## Remaining gaps

- No message enciphered with either code is known (blocker: not-attempted). The Qing catalogues of the First Historical
  Archives, the National Palace Museum (Taipei) and the Academia Sinica Institute of Modern History were searched for
  字驗 on 1 Dec 2026 with no relevant hit.
- Collation with a Ming edition of the *Wujing zongyao* and with the Song-edition text of the *Liu Tao* (宋本《武經七書》).

## Escalation

None.
