# Le Figaro, 56 notices headed V, 4 August to 16 October 1896 (catalogue 6015 to 6111)

Status: attempted, open (decoded, not read). Of 715 coded words 276 (39%) are firm, 225 (31%) likely, 165 (23%) guesses and 49 (7%) open. Only the firm words count.

## What it is

Personal notices of a pair of lovers in Le Figaro: 54 headed V and the two filed under A (15 and 16 October), in a private word code mixed with clear French. Catalogue 6015 to 6034, 6037 to 6050, 6052 to 6065, 6103 to 6105 and 6107 to 6111. Reported in issue #5158.

## Sources

The scans are Didier Müller's: <https://www.apprendre-en-ligne.net/crypto/Figaro/1896/>. `transcription.txt` has the 56 notices as printed, read from the scans by an AI model.

## Prior work

Daniel Navarro Leiva (<https://github.com/Dani-Navarr0/Ciphers>, "Le Figaro Unsolved/V family", 9 and 10 December 2026) was first on the structure of the code, the weekdays, the dates, the letter shift, drizo = être, and the clear notices. None of his files are copied here. New here are the other word meanings and the checks below.

## System and key

- Code words are a stem, a consonant that counts (b c d f g j k l m n p r s t v x z) and an ending. The first word is the weekday (abo Tuesday to ako Monday).
- The words ba.o, be.a, bi.u, bo.i are running numbers: dates (Navarro Leiva) or numbers of letters. This is open; the reading shows both, as {7=11/8}.
- Rare words: each letter is moved 6 places (hycay = neige).
- `key.tsv`: every code word with its state (firm, likely, guess, open), its meaning and its number of places. It is made from the dictionary in `scripts/read.py`.

Firm means supported by an outside check, or read by hand and then found again by the language model or the blind readers. For most words that is not proof. 102 of the 276 firm places are only weekdays and running numbers.

## Checks

- **The clear notice of 31 July** is the best support: "Merci exq. l. et souv." stands in clear, and the coded notice of 9 October has "larpo larvo fleros et galko". The meanings merci, lettres and souvenir were set before that notice was seen; larvo was corrected to exquis from it.
- **The weather** supports only *larso* (bon) and *larto* (froid). If V wrote one day before printing, the good days are 5.9 °C milder than the bad ones (Swiss average, against the season). Random dates do as well 2 times in 1,000; four delays were tried, so about 1 in 100.
- **Blind readers:** three AI readers got 77, 81 and 70% of the words right on a control text by another writer. On V they were less sure. They are the same kind of model as the one that made the readings.
- The language model does not solve the notices from the firmest words alone.

`docs/_check_reading.py` scores `reading.txt` as "readable", because it takes the guesses in brackets for solved code words. That is not the state: most sentences rest on likely words and guesses.

## Remaining gaps

- 49 places with 44 code words that have no meaning: blocker no-key-material. Almost all of these words occur once.
- 165 places with 29 guessed words (for example galda, larzo, larmo, mixo, frasa): blocker no-key-material. The context allows more than one meaning.
- 225 places with 42 likely words: blocker workable. In many the sense is supported but not which of two words (erdo and erco: t'aime or t'adore; flebo: voyage or retour). A reader who knows French private letters of the 1890s could settle some of them.
- Running numbers, dates or letter numbers: blocker workable. *erzo* = reçu depends on it.

## Escalation

- siblings: the related "P" notices of 1896 may be by the same couple (Navarro Leiva; not proven). No other V notice was found in Müller's collection for 1890 to 1899.
- clear-pages: done. The clear V notice of 31 July and a clear P notice of 17 June were used.
- known-keys: none found. The 19 undeciphered "P ... C" notices of 1896 use other code words.
- print: no printed code book with these words was found (ten sets of code words searched in Google Books, and the web). The scanned text of Le Figaro (245 of 303 issues, June 1896 to March 1897) and of five other Paris dailies (603 of 775 issues, August to December 1896) has no further V notice.
- key-rebuild: done as far as 56 notices allow.
- next step: the lovers' code list or letters, more notices by them, or a human reader of such letters.

## Files

- `transcription.txt`, `reading.txt` (output of `scripts/read.py`), `key.tsv` (output of `scripts/key.py`).
- `scripts/read.py`: the dictionary and the reading of every notice. `scripts/check.py`: letter shift, weekdays and running numbers. `scripts/kwic.py`: every place where a word stands.
- `scripts/weather/`: the weather check.
- `blind/`: what the three blind AI readers got (`set1_*.txt`), their answers (`r1` to `r3.json`) and the scoring. The control text comes from Müller's collection and is not copied here; only its word key is given (`control_key.json`).
- `results/weather.txt`, `results/weather_slide.txt`: outputs of the weather check.
- `results/calib.log`, `results/cal2.txt`, `results/hyp.txt`: outputs of the language model check. **They cannot be made again from this folder.** The model and the notices it was trained on are not here.
  - `calib.log`: hidden words of writers the model never saw: 45 to 50% found at first rank.
  - `cal2.txt`: how the model ranks right and wrong hand readings of such writers. A reading that ranks worse than 100th is mostly wrong.
  - `hyp.txt`: the model's best words for each code word beside an earlier version of the hand reading.

The scripts of the language model check and of the newspaper search, and the script that made the blind test, were removed because they cannot run from here. They stay readable in the contributor's fork: <https://github.com/chikchikchak/cyphersolver/tree/5efaafceb3743a82970062eb77480e37a6a05e3e/targets/figaro1896v>

## Commands

From this folder:

```
python -X utf8 scripts/read.py > reading.txt
python -X utf8 scripts/key.py > key.tsv
python -X utf8 scripts/check.py some_french_text.txt       # any large French text, used as a word list
sh scripts/weather/fetch.sh wx                             # MeteoSwiss and NOAA daily data, not committed
python -X utf8 scripts/weather/wtest.py wx                 # results/weather.txt
python -X utf8 scripts/weather/wtest2.py wx                # results/weather_slide.txt
cd blind && python -X utf8 bscore.py                       # control: 77, 81 and 70% of words right
cd blind && python -X utf8 bcmp.py                         # the three readers beside our reading
```

`read.py`, `key.py`, `kwic.py` and the two blind scripts were run from this folder on 30 December 2026; `check.py` and the weather scripts on 29 December.

## Credit

chikchikchak for the word meanings and the weather check; Daniel Navarro Leiva for the structure, weekdays, dates, letter shift, drizo and the clear notices; Didier Müller for the scans. Work of 29 and 30 December 2026 by an AI agent, Claude Code (Claude Opus 5.6), for chikchikchak. No person has checked it. Text CC BY 4.0, code MIT.
