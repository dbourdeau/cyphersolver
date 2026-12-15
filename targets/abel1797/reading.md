# Reading of the unglossed passages (frozen K3 and follow-up K4)

Applicability of K3 (frozen/AVENANT-C03.md): letter-bigram model learnt on the glosses, K3 -2.480 against 200 controls, best -3.139 (mean -3.513), rank 1/201: K3 applies (frozen transcription, frozen/c03.sha256). This tests the table, not the reading.

## Bue 699 Bild 75 (Paris, 12 Jul 1798), after the clear "... Rastatt [?] ... oder Frieden abhaenge."
A: ld . 10 15 65 . tq . hh . sw . oi . ut . 07 σ 31 01, then clear "glaubt man, dass ..."
  -> {Nach} dem was ich {von} ‹oi› ‹ut› weiss, [glaubt man ...]
B: (clear "... indem man versichert,") bx . ka . sw . hb . 10 15 70 . 20 σ 31 33 02 . cb . 90 15 22 43 54 21 02 30 43 67 . hq . ps . vf . 20 15 25 9 54 02 15 67
  -> dass {man} {von} {hier} den {Geist} der Revolution in ‹ps› ‹vf› gehalten
## Bue 699 Bild 86 (30 Jul 1798): 02 9 54 15 31 90 / 3 70 10 -> Taleyrand (clear: "... wendet alles an, ...")
## Bue 699 Bild 90 (Aug 1798): 70 9 2 25 . 6 9 90 3 53 . 3 70 02 90 9 20 -> nach Baras Antrag (clear: "laesst ... vielmehr ...")

Translation: "According to what I know of ‹oi› ‹ut›, [one believes] that from here one keeps the spirit of the Revolution in ‹ps› ‹vf›" ; "Talleyrand" ; "on Barras's motion".

## Count (24 words; notation {x} probable, [x] restored, ‹x› unresolved)
- Sure 14 (58.3 %): dem, was (tq), ich (hh), weiss, dass (bx), den, der (cb), Revolution, in (hq), gehalten, Taleyrand, nach (Bild 90), Baras, Antrag.
- Probable 6 (25.0 %):
  - {von} x2 (sw): code not in K3 (zw = von); "sw/zw von" noted during training; place v- in the alphabetical code list (sf versicher-, sv viel); sense.
  - {man} (ka): contemporary gloss "man" on ka at Bue 699 Bild 61; sense ("dass man").
  - {Nach} (ld): code unknown; place between ko "mit" and lr "nicht" in the alphabetical list; sense ("nach dem, was ich ... weiss").
  - {hier} (hb): code unknown; place h- between gw "Herzog" and hf "Kayser"; sense ("von hier [aus]").
  - {Geist}: 33 = s (homophone seen once in 1799, "Aeusserungen"); elsewhere 33 = y; sense ("den Geist der Revolution").
- Restored 0.
- Unresolved 4 (16.7 %): oi (place s-, after oh "sich"), ut (place wi-, between up "wieder" and ux "Wirtemberg"), ps (place t-/u-, between po "Tractat" and py "ueber"), vf (place wo-, between ux and vg "worden"); several words possible, none forced by sense.
- Strict count (sure words only): 14/24 = 58.3 %; sure + probable 20/24 = 83.3 %. Under 95 %: read in part.


## Update, 17 Nov 2026: codes found glossed in Bue 700-701 (glossed_codes.tsv)

The 1798-1799 files Bue 700 (all 42 images) and Bue 701 (Bild 35-173) were searched for the open codes. Every enciphered passage opened there has its decipherment of the time; no new unglossed passage was found, so no new held-out measurement was made and nothing was spent. The following glosses were recorded elsewhere in the file:

- sw = von (Bue 701 Bild 152, 161, 165, 170), ka = man (Bild 147, 170), ld = nach (Bild 157 "nach Spanien"), 33 = s (Bild 157, "Spanien"), ps = Teutschland (Bue 700 Bild 13; Bue 701 Bild 152), vf = wollte (Bue 701 Bild 170 "Man wollte ihn").
- oi = sicher- (Bue 701 Bild 106, "in sichern Verwahrung", written oi with a flexion mark); in Bild 75 oi has no mark, so the ending is not given: probable.
- ut and hb: not found glossed.

The alphabetical-order guesses of the first reading fit the glossed values (ps under t- = Teutschland, vf under wo- = wollte, oi under s- after oh "sich" = sicher).

Revised reading:
A: {Nach} dem was ich von {sicherer} ‹ut› weiss, [glaubt man ...]
B: dass man von {hier} den {Geist} der Revolution in Teutschland {wollte} gehalten [...]
Translation: "According to what I know from a sure ‹ut›, [one believes] that from here one wanted the spirit of the Revolution kept up in Germany"; "Talleyrand"; "on Barras's motion".

Revised count (24 words):
- Secure 18: the first 14, plus von twice, man and Teutschland.
- Probable 5: {sicherer}, {hier}, {Nach}, {Geist} and {wollte}.
- Unresolved 1: ‹ut›.
- Secure 18/24 = 75.0%. Including probable words gives 23/24 = 95.8%. Read in part.

Bild 157 has 01 where Spanien requires e. K3 gives 01 = s and σ = e, so the recorded alignment cannot yet establish ld or a new value of 33. The main-clause gloss supports vf = wollte, but the word order in the Bild 75 subordinate clause leaves that application probable.
