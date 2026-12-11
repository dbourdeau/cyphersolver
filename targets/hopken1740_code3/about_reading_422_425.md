# Höpken & Carlson, Code 3: secret Riksdag relation of 20/31 October 1740, pages 422L-425R

Riksarkivet R0003582 (catalogue 1771). Files: `transcription_422_425.txt`, `marked_422_425.txt`, mechanical decode `decryption_422_425.txt` (regenerated with `key.tsv`, 665 entries).
Verification: `verify_code3.py --chunk 422_425 --write-decryptions` → `PASS (EXACT PER-LINE MATCH: 0 unmarked departures, 5 ?-edits)` for chunk 422_425 (1315/1387 groups attested, 94.81%; 687 cipher words: 605 verbatim, 12 repaired, 12 guessed, 58 holes).

## Summary of pages 422L-425R

- **Ottoman army morale and pay:** the Porte rewards bravery with silver aigrettes, sabres and 8-10 ducats per enemy head; Grand Vizier Yeğen Mehmed Pasha handed out [2967] [2012] *çelenks* (plume decorations) in one campaign. But war discipline is lax: a Grand Vizier often brings back barely half his army, the rest going home when tired of being away. The envoys blame this on Grand Viziers who let supplies run short or are too stingy to reward bravery. Counter-examples: Köprülü at Candia, Ali Pasha of Bosnia's 30,000 Bosnians on the Sava, and Yeğen Mehmed's generosity at Orşova; when the troops have [1938]-ed, the commander's greed was the cause.
- **Decay of the Ottoman navy:** the sea power declines daily: [2106] à [2794] ships of the line, some galleys and *kangiabas*, and ships that Alexandria must supply in wartime. Old ships are broken up and none are built to replace them. The causes are an inexperienced [2260] [1740] / Grand [1065][1788] who cares only about keeping his post, and greed: shipbuilding is very expensive because everyone involved takes a cut. The excuse given is that the sea powers the Sultan might quarrel with (Russia, the Republic [2010], the [2965]s) are too weak at sea to be feared.
- **Persia and Nadir Shah:** the old religious and territorial hatred with Persia has been removed by the last peace and by exchanges of embassies. Nadir Shah has stripped his realm bare in his wars, above all in Mogolistan (India), lost treasure and most of his army to Afghan harassment on the march back, has had to send for an army from his son in Isfahan and has reimposed contributions in Persia. The Porte thinks his designs are aimed at Russia, not at itself. The Persian ambassador is travelling very slowly, apparently waiting to be assured of his master's fate; officers and attendants have been sent to meet him.
- **Russian propaganda and the Belgrade peace:** the envoys judge the gazette reports of Persian plans against the Porte to be untruths spread by Russia to undermine [2939]'s credit in [2517]. They admit that Ottoman ministers themselves cautiously use Nadir Shah's supposed war preparations to justify the unpopular Russian peace (Belgrade 1739) to the people.
- **The Habsburgs:** the [2060]ish [2317], long regarded as the Porte's mightiest neighbour after the [2731] wars ended at Carlowitz (1699) and Passarowitz (1718), had won such a superiority over the Turks that the [2117]s were respected and feared; after the last war (1737-39) the great [1104] [1907] held of the [2117]s' bravery has vanished.

## Post-decode changes & doubts

**key_v4 polish (this pass).** The chunk was moved from `key_v3.tsv` to `key.tsv` (665 entries, strictly gloss-attested). `blind_pass_422_425.txt`, `key.tsv` and `verify_code3.py` were not touched, and no cipher digit in `transcription_422_425.txt` was changed.

- **Former repairs now read verbatim:** 2620 *storvizir* (422L_13 "en storvizir", 422L_17 "storvizirens skuld"; the supplied *vizir* is gone); 1030 *rnas* (425L_13 "Persianernas", 425R_19 "2117-arnas"; the supplied *rn* is gone); 1622 *r* (424L_19 "förvärfvat"; the old cre/r repair is gone).
- **Former guesses now read verbatim:** 1626 *sta* (423L_19 "beställa"); 2394 *san* (425L_15 "osanningar"); 1588 *blo* (424L_14 "utblottat sitt rike", which replaces the old guess *ma*); 1949 *ur* (425L_11 "honnur", which replaces the old guess *eur*).
- **Former holes now read verbatim:** 2116 *caspiskahafvet* (425L_02 "vid Caspiska hafvet"); 2172 *republique* (423R_06 "republiquen", one of the sea powers); 2962 *publique* (425L_12 "i publique" plus hole 1721 and "-erna").
- **Changed key values now followed:** 1675 *om* (425L_08 "förvissad om sin herrs öde"); 1238 *altid* (425L_02 "hvilka altid hört", instead of "saltid"); 1045 *gre* (422L_16 "lä-1740-gre borta", that is "längre borta", instead of "dige"); 1063 *ra* (423L_17 "mera", 425R_13 "numera"); 2516 *ryska* (425R_03 "ryska freden"); 1412 *pp* (425R_19 "tapperhet"); 2525 *nne* (424R_19 "emot nne"; the one full gloss of 2525 is *henne*, "her", meaning the Porte).
- **New repairs forced by key_v4 values:**
  - 422L_14 1752 *ska* (single attestation): "med skapt helften" is not Swedish. Context requires "knapt" ("barely half"), so it is marked as a repair of the first group (ska to kna).
  - 424R_16 1448 *de*: the key gives "medede at förnöia". Context requires "medel" ("utvägar och medel", ways and means), so it is marked as a repair of the third group (de to l).
- **Not present in this chunk:** 1508 *tze* and 1184 *us* do not occur on 422L-425R.

**Enciphered numeral (422L_02):** the blind pass has `2283000`. This is cipher group 2283 followed by a clear `000`, not the number 2,283,000. The transcription reads `2283 000`, the marked file marks the `000` as clear text, and the reading gives "[2283]000". 2283 is not in the key, so the thousands figure stays unread.

**Digit changes in `transcription_422_425.txt`** (from earlier passes, all checked on the crops, all flagged with `?`; unchanged in this pass):

- 423R_02 `1326` to `1526?` (*sta*: kostar).
- 423R_07 `2823°` to `2825?°` (*stand*: tilstånd).
- 424R_14 `1612` to `1618?` (*ot*: emot).
- 425L_04 `1984` to `1954?` (*at*: tilfälle at).
- 425L_08 `1317` to `1817?` (*ad*: förvissad).

**Clear-text revisions against `blind_pass_422_425.txt` (all retaining `?`, checked on crops):**
- 422L_19 `wivil?` → `warit?`
- 422R_15 `wärer?` → `vourer?`
- 422R_17 `hielpsamhet?` → `frikostighet?`
- 423L_13 `nederst?` → `merst?`

**Retained clerk slips** (the crop confirms the blind digit, so the manuscript digit is kept):

- 423R_03 `1573` (*va*): "lilla vasorgen" is not Swedish; context requires *om* ("denne lilla omsorgen om flottan"), so it stays marked as a repair (va to om).
- 424R_09 `1189` (*zir*): context requires *va* ("under han ännu var lykelig"), so it stays marked as a repair (zir to va). On 424R_04 ("åtskillige zirser") it is left raw.
- 424R_09: the second `1259 1490` (*ännu*) is expunctuated in the manuscript. It is kept and decoded ("ännu ännu").
- 422L_18 / 424R_16 `1227`: confirmed 1227 on both crops. On 424R_16 context forces the guess *o* ("oroliga"); on 422L_18 it is left as a hole.

**Other repairs kept:** Nadir `Sch{cach/ach}` (×3) and `nac{ach/h}delig`, where c + *ach* stands for *ch*; `vara{+k}tig`; `{t/för}säkrad` (1697 *t*); `updi{+k}tade`; `superio{+ri}tet`.

**Guesses remaining, each a single group, each carried with the same token in the Swedish and the English:** *sci* 1750, *pli* 1706, *acht* 1693, *skatt* 2266, *hast* 2405, *bri* 1587, *cont* 1211 (×2), *o* 1227, *rt* 1040, *witz* 1811 (×2), *svu* 1066. (Group 1325 on 424L_11 `[1325]ersianerna` is left as an unread hole, not a guess.)

**Doubts:**

- 424R_17 "krigs boarne lser" (2858 *krig*, 1005 *s*, 1755 *bo*, 1722 *arne*, 1402 *l*, 1992 *se*, 1522 *r*): read verbatim but not understood.
- 425L_11 "honnur": read verbatim from 1949 *ur* (a single attestation); the expected spelling is *honneur* or *honnör*.
- 425L_14 "emom meara" may be "emot Mecca". It is left raw.
- 425L_12 `Cattun?=` (clear text) is not resolved; it may be a hyphenated verb continued in cipher by 2156.
- Holes 1729, 2117, 1768, 2423, 1740, 2658, 2731 and the number groups (2198, 2013, 2106, 2794, 2503, 2134, 2183, 2502, 2012, 2011, 2283) are left unread, and no sense is supplied for them in the English.

## Additional editorial notes

Notation follows `marked_422_425.txt` (the opening words of 422L_01 continue from page 421R): *[?x]* = value deduced from context for an unattested group; *{raw/corr}* = repaired key output; *{+x}* = letters supplied; *[NNNN]* = unread group. Clear (unenciphered) manuscript text is not marked here, except that the clear `000` after the enciphered numeral 2283 is kept as written.
