# Blind judge reading: Letters C, D, E (v1.0, 4 Dec 2026)

Judge worked only from LETTER_C/D/E.tsv and JUDGE_BRIEF.md. No key, no cipher numbers, no other reading, no web search.
Scale: S = fits a word I am confident of in context; P = fits only a guessed or doubtful word; N = fits nothing; NULL = `·`.
Strict rule applied: where two or more groups in a word are wrong, or letters must be supplied or dropped, every group of that word is P or N, not S.
Groups shown as `[?]` (no value) are scored N. Values containing `[...]` (incomplete) are scored N.

## Counts and arithmetic

| Letter | Groups | NULL | S | P | N | S+P+N | Strict S/(S+P+N) | Lenient (S+P)/(S+P+N) |
|---|---|---|---|---|---|---|---|---|
| C | 120 | 11 | 59 | 37 | 13 | 109 | 59/109 = 54.1% | 96/109 = 88.1% |
| D | 120 | 13 | 44 | 40 | 23 | 107 | 44/107 = 41.1% | 84/107 = 78.5% |
| E | 120 | 11 | 42 | 51 | 16 | 109 | 42/109 = 38.5% | 93/109 = 85.3% |
| All | 360 | 35 | 145 | 128 | 52 | 325 | 145/325 = 44.6% | 273/325 = 84.0% |

Checks: C 59+37+13+11 = 120; D 44+40+23+13 = 120; E 42+51+16+11 = 120. Totals 145+128+52+35 = 360.
Counts produced by full enumeration (scripts/judge.py over every row), not keyword search.

Verdict: none of the three passages reaches a reading standard. Each has secure stretches (mostly formulaic: numbers of letters received, addresses, titles, place names) separated by runs that do not form words.

## Letter C (Vienna, May 1772)

Polish: {...y według tego} sposobu postępuiemy. {...duplikata znalazła się.} [?Krolewski] [...] [?listownie] a Numero 1mo [?aż] ad Numero 11, {ktory dziś wespoł} z Numero 10 odebrałem. [?iestem] [in su m ło] [?11] [?od] [?Ministerium] [?ieden]; {od JWWMPana ... nie mniey iako} Numero 5to pod moiem własnym adressem [?doszedł]. {odebrałem też ... Duplikate} Numero 10 listu [?Krolewskiego], y list [che blo r fe l d]. {Pisał do Mnie} Łowczy Koronny, że Saldern Poseł imieniem Imperatorowey Rossyjskiey [?prosił] Krola, [?żeby] [?on y z] [...] [?-ami] powrocił do Warszawy y [doc] [?bezpieczeństwo] ...

English: ... we proceed in that way. [?Royal] [...] [?by letter] from No. 1 [?up] to No. 11, which today I received together with No. 10. [?I am] [...] [?11] [?from] [?the Ministry] [?one]; ... No. 5 under my own address [?arrived]. ... Duplicate of No. 10 of the [?King's] letter, and a letter [unread name]. The Master of the Hunt of the Crown wrote to me that the envoy Saldern, in the name of the Russian Empress, [?asked] the King [?that] [...] he return to Warsaw and [...] [?safety] ...

## Letter D (Vienna, May 1772)

Polish: {Ile czuię w sobie} [?zmartwienia], że interessa nasze [?tak] mało [?pomyślne] [...] osiągnęły rezolucyi, [?tyż] znayduię ulgi w [?Starosta] [te cza ne] [?y] [?Jaśnie Wielmożnego] WPana [?przyiaźni]. {No 7mo ... nie mniey No 10mo} od [?Nayiaśnieyszego] Pana. {...omyłek.} To co [?nasz] Kwilecki Poseł pisał z Berlina, [?to] [z] [?samo z tu] [sly ... ac]. [?Mniemać] [c] [?wprawdzie] nigdy [?się] nie [...] [w glo] [?wiem] [?po] [Mia ci c] [?żeby] [paś rów sza r pa no], [?ale] [?któż] [pu] [?przyszłe] [rze].

English: How much [?distress] I feel in myself that our affairs, [?so] little [?favourable], [...] reached a resolution; I [?also] find relief in [?the Starost ...] [?and] in [?Your Lordship's] [?friendship]. ... from [?His Majesty] the King. What our envoy Kwilecki wrote from Berlin, [?that] [...]. [?To suppose] [...] [?indeed] never [...] not [...] [?I know] [...] [?that] [...], [?but] [?who] [...] [?future] [...].

## Letter E (Vienna, May 1774)

Polish: [ ] Prześwietne Ministerium [kry wy t są łe ni u] [?dywan]. Miałem honor [?na ostatek] [?assygnacye] [?u] [?Cesarstwa Niemieckiego] [?JchmcPanow] w Schoenbrunnie [ ] die 22 Maij, [?a] [na y 1w ei u] [?Cesarza Niemieckiego] Jegomości, [?ktorym] zlecone [?instrukcyi] moiey [?publiczny] [?ta kędy] [?łożyłem], nie [?powtarzam] [?tu] [?com] [?mówić], bo [?tych] [...] [?że] [?samych] [...] racyi y [?argumentow] używałem [?które] ...

English: The most illustrious Ministry [...] [?Divan]. I had the honour [?at last] [...] at Schönbrunn on 22 May, [...] His Majesty the [?German Emperor], to whom [was] entrusted ... of my [?instruction] [...] [?I laid out], I do not [?repeat] [?here] [?what I] [?said], because I used [?those same] [...] reasons and [?arguments] [?which] ...

## Words credited as sense (S)

C: sposobu, postępuiemy, a Numero 1mo ... ad Numero 11 / (Latin "a ... ad"), z Numero 10 odebrałem, Numero 5to, pod, moiem, własnym, adressem, Numero 10, listu, ",", y, list, Łowczy Koronny, ze (że), Saldern Poseł, imieniem, Imperatorowa Rossyjska, Krola, powrocił, do, Warszawa+y (Warszawy).
D: ze (że), interessa, nasze (D010-011), mało, osiągnęły, rezolucyi, ",", znayduię, ulgi, w, WPana, ".", od, Pana, ".", to co, Kwilecki Poseł, pisał, z, Berlina, nigdy, nie.
E: prześwietne (except E010), Ministerium, miałem honor, w Schoenbrunnie, die 22 Maij ",", Jegomości ",", zlecone, moiey, nie, bo, racyi, y, używałem.

## Groups whose decoded value looks wrong (value kept as given)

- C014, D017, D080, D095, E099, E103: `[...]a`/`[...]ace` incomplete values.
- C034-C037 `in su m ło`: no word.
- C066-C069 `dosyc ze d ł`: expected "doszedł"; C066 `dosyc` likely wrong for `do`/`dosz`.
- C077, D044, D055 `eh`: not Polish; acts like an ending code for "-ego". Scored P.
- C081-C086 `che blo r fe l d`: no identifiable name.
- C097 `[pr]óba`: expected "pro" (prosił).
- C102, D105 `zęby`: ę for e; expected "żeby".
- C106 `?`: punctuation mid-clause.
- C117 `doc`: no fit.
- D002 `martwić`: whole-word value inside "zmartwienia".
- D012 `taki`: expected "tak". D063-D064 `nasze`: expected "nasz" (agreement with Kwilecki).
- D039-D041 `te cza ne`, D079 `sly`, D081 `ac`, D086 `c`, D096-D097 `w glo`, D100-D102 `Mia ci c`, D106-D111 `paś rów sza r pa no`, D117 `pu`, D120 `rze`: no fit.
- D088-D089 `[pr]awo dzien`: expected "prawdzie" (wprawdzie).
- D093 `sią`: expected "się".
- E005, E045 `[?]`: no value.
- E010 `ę`: expected "e" (prześwietne).
- E018-E024 `kry wy t są łe ni u`, E052-E056 `na y 1w ei u`: no fit.
- E069 `instrument`: expected "instru" (instrukcyi).
- E089 `ta`: a letter is missing ("powtarzam" needs w).
- E109 `cy`: expected "gu" (argumentow).
- E100 `ti`: expected "że" (tychże)?

## Notes

The secure parts are mostly formulaic: letter numbers, addresses, titles, place names (Saldern, Kwilecki, Berlin, Warszawa, Schoenbrunn), and set phrases ("miałem honor", "die 22 Maij"). Several values look like nomenclator words with endings added ("Warszawa"+"y", "Krol"+"a", "Imperatorowa Rossyjska"+"e y"). They are credited only where the added ending is real Polish.
