# Stanisław Grabski, Warsaw, to the Polish National Committee in Paris, dispatch no. 12, 22 December 1918

Status: no write-up (its text is already in print: the Polish original of the same text, dated 16 December, is Polskie Dokumenty Dyplomatyczne 1918 listopad-grudzień, PISM 2008, doc. 131, pp. 259-261, and the PISM English selection of 1918-1919, doc. 34. The key was recovered here from the ciphertext alone on 24 Dec 2026, before that print was found, so this is an independent re-solution. No page, by the rule for targets found already solved, as for targets/perwich).

Józef Piłsudski Institute of America, New York, fonds 2 (Adiutantura Generalna Naczelnego Wodza), 701/2/1, pp. 128-135,
with the cipher on pp. 129-133. Viewer: https://archiwa.pilsudski.org/teczka.php?nonav=0&nrar=701&nrzesp=2&sygn=1
(document list of the folder; the pages open from it).

Found and deciphered by the 24 Dec 2026 hunt lane "pilsudski" (working folder in the hunt checkout,
`research/hunt_2026-12-24/pilsudski/`, its README and `held.json`; not in this repository). The files here are copied
from its `grabski/` folder; only the import path in `mono.py` was changed (25 Dec 2026).

## The document

French, written as unbroken letters in groups of 15, five sheets: pp. 129 and 130 and 132 and 133 typed, p. 131
handwritten. 3,628 cipher letters (`python docs/_check_profile.py --measure ct.txt --letters`), 25 distinct letters,
IC 0.0756 (French plaintext level, so a substitution of single letters). The lane found no decipherment on pp. 128-135.

## The key

Simple substitution, recovered by hill climbing with a French quadgram model (`mono.py`, `lang` model `fr-modern`,
order 4, no spaces): score per letter -2.59 against -4.86 for the shuffled text (the lane's README). The script also runs
Polish and German models on the same text; their scores were not recorded. The values of cipher f, q (plain z, w) and b (plain h) were set from the
place names (Sztabinki, Porzecze, Wilna). The key is in `decode.py`:

cipher `a b c d e g h i k l m n o p q r s t u v w x y z f` = plain `p h y g m a o c x k t b r l w d u i e n f q s v z`.

Cipher n gives both b (bolcheviks, Blanche, Grabski, Brest) and an accented e (sacrés, frontières, polonaises); whether
the table had its own letter for é that the typist confused with b's, or the encipherer used n for both, is not settled.

`reading_raw.txt` is the unedited output of the key over `ct.txt`, line by line. It has not been cleaned: typist's
errors, the doubtful letters of the handwritten sheet (p. 131) and some slips of the first transcription remain
(e.g. "sansdifeerncena tionalite", "aizainy" for Wiżajny, "koncze" at the end, whose sense was not found).

## What it says

The opening, from the raw reading: "moi S Grabski vous prie faites savoir gouvernement et [Foch] que la manière dont les
Allemands évacuent Russie Blanche expose ces pays au plus affreux danger de la part des bolcheviks russes". It asks that
the Germans hand over the occupied lands to Poland zone by zone, the first zone up to a line of named places (Wysztyniec,
Wiżajny, Sztabinki, Bierzniki, Porzecze, Zabłocie, ... Kobryń, Kowel, Chobułtów, Litowiec), with shared management of
six railway lines; a French military mission at Wilno; Piłsudski's agreement with the National Committee on foreign
policy, his readiness to place the army under Foch and to let the Committee represent Poland at the peace conference
if it is enlarged by members from the country; a government uniting the three partitions; and the frontiers proposed by
the Committee, with the rivers that form them wholly on the Polish side.

## Prior art (24 Dec 2026)

- **Printed: the same text, in its Polish original.** Polskie Dokumenty Dyplomatyczne 1918 listopad-grudzień, ed.
  S. Dębski (PISM, Warsaw 2008), doc. 131, pp. 259-261: "Przywieziony przez Delegację Warszawską radiotelegram p. St.
  Grabskiego do K.N.P. z Warszawy z 16/XII-18", from AAN, KNP, 1939. Every paragraph of the decode is in it, in another
  order (the print opens with the frontiers and the rivers Uła, Berezyna, Słucz, Horyń, Uszyca; the cipher ends with
  them), and the place-name line is the same, name for name. The editor's note 80 says the Committee received the
  telegram by radio in a French version, that the many copies have errors and omissions, and that the print gives the
  Polish original brought to Paris early in January 1919 by Piłsudski's delegation. The source line also cites earlier
  prints in "Sprawy polskie I, cz. I, dok. nr 5; Sprawy polskie II, cz. V, dok. nr 2" (not seen here). English
  translation: Polish Documents on Foreign Policy, 11 November 1918 - 28 June 1919 (PISM), doc. 34, pp. 62-64.
  Both volumes are PDFs on digit.pism.pl (publication 1715, edition 1537; edition 1541), read in Chrome on 24 Dec 2026
  because the host answers scripts with an Incapsula page.
- **The cipher route is in print too.** The PDD 1918 introduction (p. 12 of the PDF) says Grabski was given French
  diplomatic ciphers by the French War Ministry for radio contact with Paris; the dispatches were taken down at the
  Eiffel Tower and deciphered at the Quai d'Orsay or the War Minister's office. A report of 19 December (PDD 1918
  doc. 145, PDF p. 343) says a dispatch with this content was sent on 16 December "szyfrem wieży Eifla". So a French
  decipherment was made at the time; it was not seen here.
- **The French wording of this cipher copy is not printed** as far as was searched: the PDD prints the Polish text
  and calls the French copies faulty. Whether no. 12 of 22 December is a re-sending of the 16 December telegram, or the
  Warsaw copy of it filed with a later date, was not settled. PDD 1918 also prints, in French, a different ciphered
  radiotelegram from Grabski, sent from Kraków and received in Paris on 23 December 1918 (PDF p. 399).
- Not found: no record in `catalogue.json` or `research/leads.json` (grep for Grabski and the Institute, 24 Dec 2026);
  no hit in the local DECODE dump `research/catalogue_harvest/decode/views.jsonl` (1,452 records, a partial dump, not
  the full database); a web search for Cryptiana / Tomokiyo found nothing on Grabski. ww1ciphers.com, Lasry's GL.htm,
  Grabski's memoirs, the Archiwum Polityczne Ignacego Paderewskiego and the "Sprawy polskie" prints were not opened.

## Images and terms

The Institute's copyright statement (www.pilsudski.org, "Deklaracja praw autorskich") allows research copies with
attribution and bars republishing images or putting them on another server without written permission. So no image,
crop or snip of these pages is kept in this repository or put on the site. The project's rule of a cipher snip on every
write-up yields to the owner's terms here (and there is no page in any case). Citation form: "[title and date],
courtesy of the Józef Piłsudski Institute of America, obtained from www.pilsudski.org".

## Not checked

- The transcription was not re-checked against the page images in this session (no write-up path, so no fetch was
  made): the lane's first transcription stands, with its doubtful letters on p. 131.
- The raw reading was not cleaned letter by letter, and no read share was measured.
- The French decipherment of the time (Quai d'Orsay / War Ministry), the KNP copies in AAN, and the "Sprawy polskie"
  prints were not seen.

## Transcription doubts

- none listed: the lane flagged p. 131 (handwritten) as having doubtful letters but did not list them one by one, and
  they were not checked against the image in this session (see Not checked).
