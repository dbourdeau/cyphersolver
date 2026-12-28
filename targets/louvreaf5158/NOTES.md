# Louvre AF 5158 and E 21249: the lines on two scribes' pen cases from Antinoé (not a cipher, a Roman calendar table)

Status: finished (27 Dec 2026). Not a cipher.

Two leather pen cases from the cemeteries of Antinoé (Antinoopolis, Egypt), found by Albert Gayet, both in the Louvre:

- **AF 5158** (also X 3638; [cl010044109](https://collections.louvre.fr/en/ark:/53355/cl010044109)), tomb C 395, dated by the Louvre 500-599 on
  style. Case of the scribe Pamio. Two lines at the top in plain Greek, an invocation to St Philotheos for "your
  servant Pamio" (Omont: ΑΓΙΕ ΦΙΛΟΘΕ ΒΟΗΘΙ / ΤΩ ΔΟΥΛΩ ϹΟΥ ΠΑΜΙΩ); the saint spearing a serpent with a human head; below, ruled lines of letters that spell nothing.
- **E 21249** (also MG 3750; [cl010042423](https://collections.louvre.fr/en/ark:/53355/cl010042423)), tomb C 494, found 1898, dated 500-699. A military saint;
  below, about twelve ruled lines, very worn.

## Reading

The ruled lines of AF 5158 are the twelve months, January to December, one line each (December runs on to a
thirteenth line). Each line has five entries, `lines.tsv`:

1. the initial of the month: Ι Φ Μ Α Μ Ι Ι Α Ϲ Ο Ν Δ;
2. the days in the month: ΛΑ 31, Λ 30, ΚΗ 28;
3. the days counted to the Nones from the 2nd: Δ 4, or Ϛ 6 in March, May, July and October;
4. the days counted to the Ides from the day after the Nones: Η 8 in every month;
5. the days counted to the next Kalends from the day after the Ides: ΙΘ 19, ΙϚ 16, ΙΖ 17, ΙΗ 18.

So line 1, Ι ΛΑ Δ Η ΙΘ, is: January, 31 days, 4 (to the Nones), 8 (to the Ides), 19 (to the Kalends of February). It is
what a writer needs to turn a day of the month into a Roman date and back.

As drawn on the 1898 plate and the Louvre photographs, 58 of 60 entries are what the Julian calendar requires. The two
that are not are the last figures of August and December:

- **August** has ΙΗ (18); the calendar requires ΙΘ (19). Clear on the 1898 plate, printed ΙΠ by Omont, and
  ΙΠ to the blind reader. A slip of the maker.
- **December**: Omont prints ΙΖ (17); 19 is required. The end of the line is nearly effaced on every photograph seen, so this is
  Omont's reading only.

**E 21249** has the same table, as far as it can be read. On photographs the lower lines give, from the bottom,
Δ ΛΑ Δ (December), Ν Λ Δ (November), Ο ΛΑ Ϛ (October), Ϲ Λ Δ (September), Α ΛΑ Δ (August), Ι ΛΑ Ϛ (July). These were read
here after the hypothesis. The blind reader (below) has Ν in the November line with high confidence, Ϲ or Є in September, an
Α or Λ in August, a closed loop in October, and the long-barred sign first in the fourth place in May and July. The first four lines and the line ends are illegible.

## How it was found and checked

1. The letters of AF 5158 (all lines but the third) were noted from the enhanced Louvre photographs before there was any
   hypothesis (e.g. line 9 "Ϲ Λ Ο ΓΗΠ", line 11 "Ν Λ Α Γ Ι Η").
2. The first letters ran Ι Φ Μ Α Μ Ι Ι Α Ϲ Ο Ν Δ, the month initials; the second entries followed the lengths of the months; the other three followed.
3. Omont's transcription, printed in 1898 and found afterwards, does not know of a calendar. Checked on the page image
   (BSNAF 1898, pp. 331-332): ΪΛΛΟΠΙΘ, ΦΚΠΟΠΙϚ, ΜΛΛΟΠΙΖ, ΑΛΟΠΙΠ, ΜΛΛΟΠΙΖ, ΪΛΟΠΙΠ, ΪΛΛΟΠΙΖ, ΑΛΛΟΠΙΠ, ΑΛΟΠΙΠ, ΑΛΛΟΠΙΖ, ΑΛΟΠΙΠ, ΑΛΛΟ / ΠΙΖ. He prints Ο
   for both Δ and Ϛ in the third entry, Π for Η, and Α for the initials of lines 9-12; that makes the "refrain" ΟΠΙ he saw at every line end.
   His Α for the initials of lines 9-12 does not fit (Ϲ Ο Ν Δ); those four rest on the reading here and on Doresse's plate (below).
   `check_calendar.py`: 8 of 8 initials (lines 1-8), 12 of 12 month lengths, 10 of 12 last figures agree with the calendar. Of 200,000 random orders of
   his lines none does as well; on the last figures alone 42 of 200,000 do. No other starting month comes near (best 1, 9 and 7).
4. A second reader (a separate Claude agent given only image crops, told nothing about the object or the
   hypothesis, asked for letter shapes) read AF 5158. It separated the third entry into two shapes, a loop with a tail and an
   open curve joined to a bar: the open curve stands in lines 3, 5, 7 and 10 and nowhere else, which are March, May, July and October. It saw
   two peaks (ΛΑ) in lines 1, 3, 5, 7, 8, 10 and 12 and one in 4, 6, 9 and 11. It could not read the end of
   line 12 or line 13. A second agent did the same for E 21249.

The calendar was found by looking at these letters, so the count of 58 is a description, not a test. The tests are points 3 and 4: Omont's letters
of 1898 and the blind reader's third entry.

## What had been said

- H. Omont, *Bulletin de la Société nationale des Antiquaires de France* 1898, 330-332 with plate: "une invocation ou litanie gnostique (?)", the lines ending in "une sorte de refrain".
- P. Perdrizet, *Revue des études grecques* 16 (1903) p. 53 n. 4, and *Revue des études anciennes* 13 (1911) 235-236: Ephesian letters (Ἐφέσια γράμματα).
- G. Lefebvre, *Recueil des inscriptions grecques-chrétiennes d'Égypte* (1907) no. 778, after S. de Ricci: "Suivent douze lignes sans suite".
- Petit guide of the Musée Guimet (1912) p. 5: "litanie gnostique". H. Leclercq in the *DACL* (Calame; Philothée) repeats Omont and Perdrizet.
- J. Doresse, *Bulletin de l'Institut d'Égypte* 33 (1950-51) p. 216 n. and pl. I: a cryptogram whose key could not be guessed, "un cryptogramme ou peut-être une table mathématique"; again in
  his "Cryptography" entry in the *Coptic Encyclopedia* (Claremont online edition), where it is his example of an unread cryptogram.
- A. Rogozhina, Oxford thesis on St Philotheos, ch. 1, p. 10 n. 3: probably an incantatory or apotropaic formula, a Gnostic litany or *voces magicae*.

No published reading as a calendar was found (web searches, 27 Dec 2026). Not seen: F. Calament, *La révélation d'Antinoé* (2005) and her
1989 article; Durand and Calament (2013) no. 38; *L'art copte en Égypte* (2000) no. 36; *Egypt: Faith after the Pharaohs* /
*Ein Gott* (2015) no. 211 (E 21249). One of these may have it, so no claim to be first is made.

Parallel for the counting: in the *Hemerologia* tables the day after the Kalends of September is marked delta, the fourth day
before the Nones, and the day after the Nones eta, the eighth before the Ides (I. Bultrighini, "Calendars of the Greek East under Rome",
ch. 2, on Florence, Laur. Plut. 28.26 f. 49r; the earliest manuscripts are of the early ninth century; [UCL copy](https://discovery.ucl.ac.uk/id/eprint/10115448/)). The Δ and Η of the pen case are the same numbers.

## Doresse's plate (seen after the reading)

Plate I of the 1951 article (IA `BIE33`, leaf 154) is a photograph of AF 5158 whose letters look outlined for
printing, by someone with no calendar in mind. It shows Ϲ, Ο and Ν as the initials of lines 9-11, where Omont printed Α,
and ΙΗ at the end of June, August and November. The December line starts ⲀΛΑ or ΔΛΑ and its end is illegible. It was
read here with the calendar known.

## Transcription doubts

- line 6 last letter (June) - read: Η; checked: image, decode, transcription; two uprights on the 1898 plate and on Doresse's plate, Π in Omont, but a Ζ-like top in the Louvre photograph
- line 8 last letter (August) - read: Η; checked: image, decode, transcription; five uprights clear on the plate; the calendar requires Θ, so kept as written
- lines 10 and 11 last letters (October, November) - read: Ζ and Η; checked: image, decode, transcription; weak on the Louvre photographs, Ζ and Π in Omont; Doresse's plate has two uprights in November and a weak October
- line 12 end (December) - read: ΙΖ?; checked: image, decode, transcription; nearly effaced, from Omont only; Doresse's plate has nothing legible after ΠΙ

## Remaining gaps

- E 21249 lines 1-4 and line ends - blocker: illegible; worn on both photographs seen; raking light or RTI would help
- E 21249 band of letters at the top of the case - blocker: illegible; starts perhaps ..ΙΗΗΝΟΝ, not read
- AF 5158 end of the December line - blocker: illegible; Omont's ΙΖ not verified

## Escalation

- [x] siblings: the other Antinoé pen cases on the Louvre site opened; E 21249 has the same table, E 27083 (Virgin, Gabriel, Michael) has none
- [n/a] clear-pages: an object, not a file of papers
- [n/a] known-keys: no key; the lines are letter-numerals
- [x] print: Omont 1898, Perdrizet 1903 and 1911, Lefebvre 1907, DACL, Doresse 1951, Rogozhina
- [n/a] key-rebuild: no key
- [x] retry: June, August and December read again on the 1898 plate at page resolution

## Images

Omont's plate (1898, public domain) via the Internet Archive (`bulletinsocinationaleantiqu1898`, leaf n354); the Louvre's own photographs (© Musée du Louvre) are linked, not
copied. A Commons photograph by Rama ("Writing case-AF 5158-IMG 3361", CC BY-SA 3.0 fr) was also used for lines 5-9.
