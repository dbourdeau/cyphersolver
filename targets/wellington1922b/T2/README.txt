Blind transcription T2: Wellington letters of 1922 (CEHM DCXXI.6.624.1, DCXXI.7.647.1, DCXXI.7.657.2)
Transcriber: Claude (AI agent, Opus), working only from the images in sources/raw/narvaez_push_2026-11-25/cehm/.
Start: Sat Nov 28 12:28:18 EST 2026
End:   Sat Nov 28 12:46:40 EST 2026

Blind rule kept: no other project file was opened (no NOTES, no transcriptions, no T1, no research files). Nothing was deciphered. No web access.

Method
- Image sizes read with sips. Text-line positions found with a row-darkness profile (Python PIL, run with python3 -I; PIL loaded from the user site-packages path added inside the script).
- Each typed page was cut into overlapping half-width bands at 2x, then every cipher group was enlarged to 3.3x-9x in crops/ (only crops/ was written to).
- 3 against 5: in this typeface 5 has a short vertical stem at top left under a flat top bar; 3 has a flat top bar followed by a diagonal and no stem. Each group was checked for this at 4.5x or more. 0 (digit) is a narrow oval; 1 has a flag and no foot serif, unlike lower-case l.
- The red letter runs on 657.2 have pencil diagonal strokes over many letters. These were read with a red-minus-green image (removes grey pencil and leaves red ink) next to the green channel. Purple text under the grey archive watermark (624.1 page 2) was read with a purple-isolating view.
- Faint pencil slips were read on contrast-stretched greyscale crops.
- Group rule used: a group is a run of cipher signs between clear words. A run that continues over a line break is one row with "/" at the break. Where a red run directly follows a purple run, or where two runs are separated by a typed space only with no hyphen joining them, they are separate rows (noted "follows ..."). A space typed inside a hyphen chain ("0 3", "05- AFLF") is kept as typed in the same row.
- Ink: 647.1 is typed entirely in red. 624.1 and 657.2 are purple, with red letter runs in 657.2. On 657.2 .0004 the left part of the sheet is browned, and there the same purple ribbon looks black; these groups are given as purple.
- Paragraph numbers count per letter across pages (657.2 page 2 starts at paragraph 7; 624.1 page 2 begins as the continuation of paragraph 5). 657.2 .0006 holds only the closing and signature (plus show-through from page 2); no groups.

Counts
- groups.tsv: 91 rows. L3 (6.624.1): 11; L4 (7.647.1): 11; L5 (7.657.2): 69 (50 purple, 19 red; red rows: L5.03, .12, .20, .22, .26-.30, .35, .36, .38, .39, .41, .43, .49, .52, .68, .69).
- Doubtful or overtyped signs inside groups: 42 (L3 6, L4 2, L5 34).
- slips_624_657.tsv: 624.1 .0001 22 lines; 657.2 .0001 14, .0002 25, .0003 25 lines. slip_647.tsv: 20 lines.

Doubtful signs in groups ([most likely|other], {top^under?} = overtyped)
L3.10 {E^?} heavy blot after JCB
L3.11 [L|E] after -12-28-; {J^?} in GJ; {K^?} in KJCN; 5[5|3] on line 5 (L-3-2-24-5?-); {N^?} in 12-7-N-5
L4.01 [+|-] between 24 and 03; {N^?} final N
L5.03 {N^?}XKW
L5.06 [E|F]CF
L5.09 2-[5|3]-24
L5.16 08[+|-]06
L5.22 [X|K][K|X]KONGVO[Q|O]VRU EV
L5.26 XLDY[U|N]EMREYHNODT
L5.27 XR{N^?}[E|A]VJYHNXD (4th letter could also be L)
L5.29 VR{N^?}EPLMOGQHB
L5.30 EJWWWKQ[T|I]WMUUD
L5.31 CNE-2-A-3-{2^?}4
L5.33 CN-06-{3^?}2-28
L5.35 UHFVREEVVM{N^?}NS
L5.38 KDDVLG[Q|O]ECVUKSV
L5.39 TR{N^?}T
L5.41 EETEKC[P|R]NWGDU
L5.42 ...-05-{N^?}
L5.43 K[U|N]C[Q|O]ECVULSV
L5.49 NR[U|N]I[O|Q]Q[O|Q]{N^?}C[Q|O]R
L5.52 [H|N]KKODRE
L5.53 02-24-{Z^?}NL-24
L5.60 ...-5-{N^?}
L5.61 L{F^?}I-05-N (F over a round letter)
L5.63 KJLF-05-N-{5^?}
L5.67 02{-^?}27 (hyphen over a round blot)
L5.68 HRO[O|Q]WKW
L5.69 PVGEYG/O{N^?}

Other points to check (not counted as doubtful signs)
- L3.01 and others: line ends without a hyphen inside a chain (noted per row).
- L5.12 HROOXKW: first H darker, maybe overtyped.
- L5.24: extra curved stroke on K of KJH (pencil or overtype).
- L3.09: pencil note above the group, "[1º|pl] capital".
- Handwritten pencil notes on 657.2 .0004: "Luis" after NXKW; "don Luis" at "en el despacho"; "C. P." and "papá de" in the right margin; "G. R." in the left margin; left margin block "apartado / nombres de guerra / dirección en / Tiburcio Cuellar". Not transcribed line by line, as they are not on the slips.

Doubtful readings on the slips
624.1 .0001: line 8 faint [de] after "grupos".
657.2 .0001: Tomas (blot, accent hidden?); [Barilos|Bavilos]; [Mollán|Mollan]; [Seavell|Searell].
657.2 .0002: [aprehención|aprehensión]; struck word after "en clave."; [padre de|parte de]; [acatlan|acaltan]; struck word in "la sierra"; "1132" at top may be a later mark.
657.2 .0003: [González|Gonzáles]; struck line "que ? esta"" with illegible middle word.
647.1 .0001: [Lopez|Lopz].
