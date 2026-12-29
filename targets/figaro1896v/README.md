# Le Figaro, notices headed V, 1896: transcription and scripts

Material behind issue #5158 (catalogue 6015 to 6111). A partial reading: 39% of the coded words firm, 31% likely, 23% guesses, 7% open.
Licence: code MIT, text CC BY 4.0. Credit: chikchikchak. Written by Claude Code (Claude Opus 5.6) for chikchikchak; no person has checked it.

Daniel Navarro Leiva was first on the structure of the code, the weekdays, the dates, the letter shift, drizo = être and the clear notices
(<https://github.com/Dani-Navarr0/Ciphers>, "Le Figaro Unsolved/V family"). His files are not copied here. The scans are Didier Müller's
(<https://www.apprendre-en-ligne.net/crypto/Figaro/1896/>).

## Files

- `transcription.txt`: the 56 notices, as printed. `reading.txt`: the output of `scripts/read.py`.
- `scripts/read.py`: the dictionary (A firm, B likely, G guess) and the reading of every notice.
- `scripts/check.py`: letter shift, weekdays and running numbers. `scripts/kwic.py`: every place where a word stands.
- `scripts/weather/`: the weather check.
- `scripts/news/`: the search for more V notices in the scanned text of whole newspapers (Hugging Face, `PleIAs/French-PD-Newspapers`).
- `scripts/model/`: the language model check (CamemBERT trained further on other Figaro notices).
- `blind/`: the three blind AI readers: what they got (`set1_*.txt`), their answers (`r1` to `r3.json`) and the scoring.
- `results/`: outputs.

## Running (from this folder)

```
python -X utf8 scripts/read.py > reading.txt
python -X utf8 scripts/check.py some_french_text.txt       # any large French text, used as a word list
sh scripts/weather/fetch.sh wx                             # MeteoSwiss and NOAA daily data, not committed
python -X utf8 scripts/weather/wtest.py wx                 # results/weather.txt
python -X utf8 scripts/weather/wtest2.py wx                # results/weather_slide.txt
cd blind && python -X utf8 bscore.py                       # control: 77, 81 and 70% of words right
cd blind && python -X utf8 bcmp.py                         # the three readers beside our reading
```

`read.py`, `check.py`, the weather scripts and the two blind scripts were run again from this folder on 29 Dec 2026, the weather with newly downloaded data. They gave the
numbers of the issue: Swiss average gap 5.9 °C, chance 0.002, none of 27 slid positions as good.

The scripts in `scripts/model/` and `scripts/news/` are here to show the method. They will not run as they stand: they need several GB of
downloads, a trained model, and a file of other Figaro notices (`ads2.json`) taken from Müller's collection, which is not ours to share. They
were not run again. The control text of the blind test comes from the same collection, so only its word key (`control_key.json`) is given, and `mkblind.py` cannot rebuild it.

## Results kept

- `weather.txt`, `weather_slide.txt`: the weather check.
- `calib.log`: hidden words of writers the model never saw: 45 to 50% found at first rank.
- `cal2.txt`: how the model ranks right and wrong hand readings of such writers. When the reading ranks worse than 100th, it is mostly wrong.
- `hyp.txt`: the model's best words for each code word of V beside an earlier version of the hand reading.

## Limits

See the issue. In short: "firm" isn't proof for most words, the model does not solve the notices from the firmest words alone, and
the blind readers are the same kind of model that made the readings.
