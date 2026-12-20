# Notes — `delahaye1665` (BnF MS Mélanges de Colbert 134bis, fols. 694v–705v and 707r–709r, `f271L`–`f282L` and `f283R`–`f285R`)

## Historical Context

Written from **Pera de Constantinople** by **Denis de La Haye-Vantelet**, French ambassador to the Sublime Porte, these two December 1665 dispatches inaugurate La Haye's Constantinople embassy (1665–1670):

- **Letter 1 (23 December 1665, copy to Louis XIV, fols. 693r–705v / `f269R`–`f282L`):** Following a clear-text account of his voyage aboard *Le Cesar* via Malta and the news that the Genoese envoy Count Durazzo had obtained Capitulations from the Grand Seigneur, La Haye reports in cipher his consultations with the Venetian Bailo, his sharp diplomatic protest against Genoese establishment at the Porte, his tense 15 December audience with the Grand Vizier (Köprülü Fazıl Ahmed Pasha), and his dragoman Fontaine's subsequent exchanges with the Caimacan and Vizier over French grievances (including the imprisonment of La Haye's father, Jean de La Haye-Vantelet) and threats of French recall.
- **Letter 2 (25 December 1665, duplicata to Jean-Baptiste Colbert, fols. 707r–709v / `f283R`–`f286L`):** Enclosing the copy of his dispatch to the King, La Haye reports expectations of violent upheaval in the Ottoman Empire, notes surprising Venetian requests for French ships through the *kâhya* at the very moment he is protesting the Vizier's haughtiness, relays English ambassadorial rumours about French naval weakness, and concludes that only firmness and fear will move the Vizier.

## Method, tools and checks

- **Key source:** S. Tomokiyo's Cryptiana chart for the Colbert–De la Haye 1665–1667 cipher (`louisxiv0.htm`, reconstructed from BnF MS Mélanges de Colbert 144, fol. 483, 30 July 1667), extended with the 7 primary clerk glosses directly verified on Colbert 144 fols. 483r–484v in sibling PR #2839 (`delahaye1666`: `b=e`, `59/60/61=null`, `83=Candie`, `87¨=ou`, `99¨=qui`), totaling 119 primary entries in `key.tsv` (zero context guesses added). Per tasking instructions, the Round-2 gloss search across surrounding Colbert volumes is not repeated here; see PR #2839 (`delahaye1666/NOTES.md`).
- **Blind transcription:** Two independent blind readers transcribed all 28 cipher-bearing pages (398 lines: 330 in Letter 1, 68 in Letter 2) from BnF Gallica IIIF v3 1500 px scans (`ark:/12148/btv1b100356263`, `f271`–`f285`) with 0 line-count mismatches and **93.05% exact agreement** (5,661 / 6,084 aligned token slots). All 392 disputes were adjudicated visually by a third blind tie-breaker (`A=203, B=168, NEITHER=10, UNSURE=11`). Zero digits or diacritic marks were altered after the blind merge to fit decoded words.
- **Replay check:** `docs/_replay.py delahaye1665 --check` confirms 100% mechanical reproducibility across all 71 cipher runs (`words`: 1,636 / 2,038 = **80.3%** exact, **80.5%** with `i/y`, 388 marked, **0 unmarked**, 0 dropped, 0 added, 9 unread, 311 open codes; `units`: 5,243 / 5,696 = **92.0%** exact, **92.2%** with `i/y`, 426 marked, **0 unmarked**); result: `reproduces (every difference marked)`.
- **Matched control:** `control.py` performs 1,000 random shuffles of the 28 single-letter codes (`kind == 'letter'`) scored against `lang/lexicons/fr.json.gz` (43,478 words, zero custom additions, seed 1665). True key French lexicon coverage is **7,390 / 8,536 = 86.57%** vs. null mean **61.47%** (`sd = 4.59%`, max `74.17%`, `0 / 1000` shuffles >= true, **`z = +5.47`**, **`p = 0.000999`**). Output in `control_out.txt`.
- **Open-code comparison against sibling target `delahaye1666` (PR #2839):**
  - `52` (open in `delahaye1666`): **32x** in `delahaye1665` — context hypothesis (`translation.md` only): `[the Vizier?]`
  - `66¨` (open in `delahaye1666`): **18x** in `delahaye1665` — context hypothesis: `[Monsieur / M.?]`
  - `92` (open in `delahaye1666`): **10x** in `delahaye1665` — context hypothesis: `[ca/pa?]` (`[ca]pitulations`)
  - `97¨` (open in `delahaye1666`): **5x** in `delahaye1665` — context hypothesis: `[ap/ra?]`
  - `36¨` (open in `delahaye1666`): **5x** in `delahaye1665` — context hypothesis: `[grand?]`
  - `57¨` (open in `delahaye1666`): **4x** in `delahaye1665` — context hypothesis: `[jo?]` (`tou[jo]urs`)
  - `51¯` (open in `delahaye1666`): **4x** in `delahaye1665` — context hypothesis: `[ya?]`
  - `48¯` (open in `delahaye1666`): **4x** in `delahaye1665` — context hypothesis: `[xi/di?]` (`di[xi]esme`)
  - `62` (open in `delahaye1666`): **2x** in `delahaye1665` — context hypothesis: `[the Vizier / Porte?]`
  - `39¯` (open in `delahaye1666`): **2x** in `delahaye1665` — context hypothesis: `[Venice?]`
  - `18¨` (open in `delahaye1666`): **1x** in `delahaye1665` — open
  - `40¯`, `64`, `48¨`, `81` (open in `delahaye1666`): **0x** in `delahaye1665`
  - Additional recurring open codes in `delahaye1665` (absent in `delahaye1666`): `54` (16x, `[the Caimacan / minister?]`), `52¯` (10x, `[ye?]`), `88¨` (9x, `[on/ont?]`), `94¨` (9x, `[pi/pa?]`), `65¨` (6x, `[Majesty?]`), `56¨` (4x, `[ju?]`), `38¯` (4x, `[ship / vessel?]`), `66` (4x).
- **Clear-text and spelled-out neighbours of `52` (context only, not a primary gloss):**
  - `f273R.L01` (clear text immediately after `52` on `f273L`): `"J'enuoié demander audiance du Visir le 13e."`
  - `f279R.L04` (clear text): `"la rayson qui a esté escrite cy deuant au Visir"`
  - `f281R.L10` (clear text after `62` / `54` on `f281R`): `"au retour du Visir"`
  - `f284R.L09` (spelled-out cipher letters right after `52` on `f284R.L03, L06`): `"m'ont temoigné" q u e l e vi s i r "s'estoit"`
  - `f285R.L13` (clear text right after `52` on `f285R.L05, L07`): `"On ma voulu dire que Le Visir avoit parlé de rompre"`
- **Tools and AI:** Google Gemini (prior-art check, independent Blind Readers A and B, Blind Tie-Breaker, draft package build, and all five repo check scripts); BnF Gallica IIIF v3; `replay.py`; `control.py`.

## Transcription doubts

The 12 highest-impact non-gutter doubts are ranked below for Will Williams's blind eye-check (done 20 Dec 2026; results on each line) (bounding boxes are on the 1500 px wide full-opening BnF IIIF scans `fNNN/full/1500,/0/default.jpg`). Each exemplar represents a systematic digit or diacritic confusion class across the 28 pages (gutter-clipped tokens are excluded here and listed under `## Remaining gaps`):

- `#1` `19¯` vs `16`/`18¯` (`f272R.L01` tok 7/14; 1500 px box `[765, 72, 1440, 162]`; affects 44 marked words) - read: `r[e]cepvoir` (`ricepvoir`); checked: image, decode, transcription, human eye (digit/mark: `19¯` vs `16`/`18¯`). Eye check (W. Williams): last digit `9`; `19¯` confirmed as read, so the misfit is not a reading error.
- `#2` `99¨` vs `98¨` (`f272L.L18` tok 2/18; 1500 px box `[60, 1007, 735, 1097]`; affects 23 marked words) - read: `qu[e] [..]` (`qui [..]`); checked: image, decode, transcription, human eye (digit `9` vs `8`). Eye check (W. Williams): last digit `8`; corrected to `98¨` (`que`), now exact.
- `#3` `76¯` vs `26¯` (`f271R.L10` tok 10/18; 1500 px box `[765, 567, 1440, 657]`; affects 17 words) - read: `l'etabli[sseme]nt` (`letabli{76¯}bant`); checked: image, decode, transcription, human eye (digit `7` vs `2`). Eye check (W. Williams): undecided; left as read.
- `#4` `43` vs `43¯` (`f271R.L17` tok 7/10; 1500 px box `[765, 952, 1440, 1042]`; affects 16 words) - read: `a[..]c` (`a{43}c`); checked: image, decode, transcription, human eye (diacritic mark: macron `43` vs `43¯`). Eye check (W. Williams): no bar; `43` confirmed as read.
- `#5` `24` vs `24¨` (`f277L.L16` tok 5/17; 1500 px box `[60, 900, 735, 991]`; affects 16 marked words) - read: `[et] de plus` (`g de plus`); checked: image, decode, transcription, human eye (diacritic mark: trema `24` vs `24¨`). Eye check (W. Williams): no dots; `24` confirmed as read.
- `#6` `98` vs `98¨` (`f271R.L18` tok 1/12; 1500 px box `[765, 1007, 1440, 1097]`; affects 15 marked words) - read: `[que] le sieur` (`da le sieur`); checked: image, decode, transcription, human eye (diacritic mark: trema `98` vs `98¨`). Eye check (W. Williams): two dots seen; corrected to `98¨` (`que`), now exact.
- `#7` `93` vs `93¨` (`f278L.L11` tok 3/16; 1500 px box `[60, 654, 735, 745]`; affects 13 marked words) - read: `l'em[pere]ur` (`lemcareur`); checked: image, decode, transcription, human eye (diacritic mark: trema `93` vs `93¨`). Eye check (W. Williams): no dots; `93` confirmed as read.
- `#8` `74` vs `74¨` (`f271R.L02` tok 9/19; 1500 px box `[765, 127, 1440, 217]`; affects 12 marked words) - read: `conp[l]i[me]nter` (`conpboibanter`); checked: image, decode, transcription, human eye (diacritic mark: trema `74` vs `74¨`). Eye check (W. Williams): two dots seen; corrected to `74¨` (`me`); the word stays marked for the `l`.
- `#9` `25` vs `25¯` (`f272L.L17` tok 12/16; 1500 px box `[60, 952, 735, 1042]`; affects 12 marked words) - read: `d'amba[ssa]deur` (`dambashdeur`); checked: image, decode, transcription, human eye (diacritic mark: macron `25` vs `25¯`). Eye check (W. Williams): no bar; `25` confirmed as read.
- `#10` `45` vs `45¯` (`f272L.L18` tok 5/18; 1500 px box `[60, 1007, 735, 1097]`; affects 7 words) - read: `a[..]oit` (`a{45}oit`); checked: image, decode, transcription, human eye (diacritic mark: macron `45` vs `45¯`). Eye check (W. Williams): no bar; `45` confirmed as read.
- `#11` `77` vs `27` (`f271L.L01` tok 5/17; 1500 px box `[60, 72, 735, 162]`; affects 7 marked words) - read: `qu'i[l]` (`quibo`); checked: image, decode, transcription, human eye (digit `7` vs `2`). Eye check (W. Williams): undecided; left as read.
- `#12` `73` vs `73¨` (`f273R.L02` tok 12/16; 1500 px box `[765, 142, 1440, 233]`; affects 4 words) - read: `d'[a]lle[..]gne` (`dalle{73}gne`); checked: image, decode, transcription, human eye (diacritic mark: trema `73` vs `73¨`). Eye check (W. Williams): no dots; `73` confirmed as read.

## Remaining gaps

- 311 open-code positions in `replay.tsv` (unglossed nomenclator and syllable codes including `52`, `66¨`, `54`, `92`, `52¯`, `88¨`, `94¨`, `65¨`, `97¨`, `36¨`, `57¨`, `51¯`, `48¯`, `56¨`, `38¯`, `66`, `62`, `39¯`, `18¨`) - blocker: open-codes; none appeared with a contemporary interlinear clerk gloss in Colbert 144 fols. 483r–484v, so all are omitted from `key.tsv` and left strictly as `[..]` in `reading.md`.
- 38 gutter-clipped or blotted tokens across `f271L`, `f272L`, `f273L`, `f276L`, `f276R`, `f277L`, `f279R`, `f280R`, `f281L`, `f281R`, `f284L` - blocker: illegible; Blocker: cut at the binding; needs a better image. Excluded from Will's 12-spot eye-check list and left open as `[..]` in `reading.md`.

## Open avenues

- **Human eye check done (W. Williams, 20 Dec 2026):** the 12 ranked spots were checked blind (arrow from below; example digits from the same pages, A/B shuffled). Three tokens were corrected (`99¨`→`98¨` on f272L.L18, `98`→`98¨` on f271R.L18, `74`→`74¨` on f271R.L02); seven were confirmed exactly as the blind readers copied them; two were undecided. Because most were confirmed, the remaining marked words are misfits of the 1667 key, not reading errors: a glossed 1665–66 De la Haye letter (none found in BnF; possibly in the Archives des Affaires étrangères, Correspondance politique Turquie) is the route to more.
- **Primary archival gloss search in other 1665–1667 Colbert–De la Haye volumes:** Locating a contemporary deciphered copy or key sheet for the 1665–1667 nomenclator in BnF MS Mélanges de Colbert or MAE Correspondance Politique Turquie would close the remaining recurring nomenclator codes (`52`, `54`, `66¨`, `65¨`, `39¯`, `38¯`, `36¨`, `92`). See sibling PR #2839 (`delahaye1666/NOTES.md`) for the Colbert 144 fols. 483r–484v glosses already incorporated.
- **Physical or flat-bed inspection of gutter-clipped verso edges:** Re-imaging the inner binding edges of `f271L`–`f284L` would recover the 38 gutter-clipped or blotted tokens.

## Escalation

- [x] siblings: inspected all 20 openings (`f268`–`f287`, fols. 692v–710r) of BnF MS Mélanges de Colbert 134bis (`ark:/12148/btv1b100356263`) and linked sibling PR #2839 (`delahaye1666`, BnF MS Mélanges de Colbert 138 and Colbert 144 fols. 483r–484v); per tasking instructions, Round-2 gloss search across additional volumes was not repeated.
- [x] clear-pages: inspected all clear-text openings and interleaved passages (`f269R`–`f271L`, `f282R`–`f283L`, `f285R`–`f286L`); confirmed zero contemporary clear copies and zero interlinear clerk glosses anywhere in fols. 693r–709v.
- [x] known-keys: applied the 119-entry primary `key.tsv` from S. Tomokiyo's Cryptiana 1667 chart plus the 7 Colbert 144 primary clerk glosses verified in PR #2839 (`delahaye1666`), achieving 92.0% unit-exact and 80.3% word-exact mechanical reproduction with zero context guesses.
- [x] print: checked live cyphersolver repo (`origin/main` `10b6e5b`), open PRs, S. Tomokiyo's Cryptiana (`louisxiv0.htm`), and Özkan Bardakçı (2025, *Dix-Septième Siècle* 307, pp. 295–312); confirmed no full decipherment exists in print (only 5–8 word opening snippets on Cryptiana).
- [x] key-rebuild: audited all recurring open codes against `delahaye1666` (`52`, `66¨`, `92`, `97¨`, `36¨`, `57¨`, `51¯`, `48¯`, `62`, `39¯`, `18¨`, plus `54`, `52¯`, `88¨`, `94¨`, `65¨`, `56¨`, `38¯`, `66`) and documented clear-text `Le Visir` neighbours while keeping all unglossed codes out of `key.tsv` per the primary-evidence rule.
- [x] retry: replayed `key.tsv` mechanically across all 71 cipher runs (`docs/_replay.py delahaye1665 --check`: 80.3% word-exact, 92.0% unit-exact, 0.0% unmarked differences) and ranked the top 12 non-gutter digit/diacritic doubts with 1500 px bounding boxes for Will Williams's blind eye-check (done 20 Dec 2026; results on each line).
