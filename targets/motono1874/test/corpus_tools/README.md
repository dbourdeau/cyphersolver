# How the two training texts in v1/work/lm were made (11 Dec 2026)

- `corpus_telegram.txt`: `python -I build_corpus.py <repo>/targets <gakumon_kana_raw.txt> <outdir>` collects the kana
  plaintexts of meiji1874, kagoshima1879, army1901, army1901in and army1902 in this repository.
- `corpus_gakumon.txt`: Fukuzawa Yukichi, 学問のすすめ, Aozora Bunko card 47061, file 47061_ruby_28378.zip
  (SHA-256 aeaa2fffa2de412163da8a4267550e5f23b5fc75a5ef321a73e7fe5d570a3b54), ruby readings put in place of their
  kanji by `aozora_clean.py`, converted to katakana by `tokana.swift` (the macOS Japanese tokenizer's Latin
  transcription, then Latin to katakana; it runs on macOS only, so the converted file is shipped), then normalised to
  the 1874 grid's alphabet by `build_corpus.py` (small kana full size, オ to ヲ, ヰ to イ, ヱ to エ, long-vowel mark dropped).
  The tokenizer gives modern readings, some wrong for this text; it is a rough model of Meiji Japanese kana.
