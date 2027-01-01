# Galeazzo Visconti, two cipher letters 1528-1529 (catalogue 179, DECODE R4230, R4256)

Class since 1 Jan 2027: **read (at least 75% of the cipher words)**, by the thresholds of README Conventions; the counts are unchanged. Lines that cite the 95% bar are older.

**22 Oct 2026, reading audit** (George Lasry's test: can sentences be built and translated?): fr. 3045 f. 28 was graded C on the "Italian text" section of fr3045_f28_final.md, which predates the push pass. With the push-pass readings (l.5 "come batale perduta", l.20 "obstante", l.2 "lui") the letter builds sentences; one clause (l.12-15) and the l.18 place name stay open besides the keyless codes. Per-document C overturned to B. Claim unchanged. The running Italian text in that file should be rewritten with the push-pass readings.

Read: 1408 of 1477 cipher glyphs read as sense (95.3%, measured by script over the two token files). Both letters
are at or above the read bar: fr. 3096 f.91 667/699 = 95.4%; fr. 3045 f.28 741/778 = 95.2% after the push pass of
22 Sept 2026. The margin is thin: without two judgement calls on fr. 3045 ("lorro" = loro, +2; "lui" with the
unique dotted p taken as U from sense only, +3) that letter is 736/778 = 94.6% and the target would be read in part.
16 Nov 2026: counted over cipher words, both letters are read in part (fr. 3045 f. 28 88.3%, fr. 3096 f. 91 89.7%; see the two sections before Remaining gaps); the glyph figures above are shares of signs.
Key: partial (the letters are recovered; the numbered nomenclator is not). Written up 22 Sept 2026 as
https://dbourdeau.github.io/cyphersolver/visconti1529.html (upgraded from read in part the same day).

## Sources

- **Letter 1, DECODE R4230**: BnF fr. 3045 f.28, no. 24. Galeazzo Visconti to Angelo Bolano, Alessandria, 15 Oct 1528.
  Gallica btv1b9060156p view 54 (address leaf view 55). DECODE: "BNF_Français_3045_028", 12 Oct 1528, Non-decrypted.
- **Letter 2, DECODE R4256**: BnF fr. 3096 f.91r, no. 47. Visconti to Francis I, "in campo in la pieve de Loccate",
  15 June 1529. Gallica btv1b9060015d view 94 (right half). DECODE: "BNF_Français_3096_091", 12 June 1529,
  Non-decrypted. DECODE files it correctly under fr. 3096; the error is in catalogue 179, whose shelfmark reads
  "Français 3045 (2 items)".
- **Dates.** Both clear closes read "ali XV" on the image (checked 22 Sept 2026 on the Gallica natives): "Da Alexandria
  ali XV de ottobre 1528" and "Datum in campo in la pieve de Loccate ali XV de Giugno M D XXIX". The V is written
  like a y with a long tail, which is probably why Tomokiyo and DECODE read "12". The dates here are 15 Oct 1528
  and 15 June 1529.
- Same cipher as targets/visconti1528/ (Landriano, 30 Aug 1528, fr. 3034 f.154).

## Prior art

- George Lasry's key table (05/11/2023), "BNF Francais 3045f28 and 3034f154 - Italian", on Tomokiyo's cryptiana
  GL.htm, section "Galeaz Vesconte's Cipher (1528-1529)". Key only; no plaintext of either letter published.
- DECODE R4230 and R4256: "Non-decrypted".
- A web search (22 Sept 2026) found no edition of either letter.
- So the key was known before the attempt; the texts were not.

## Files

- KEY.md: the working key from the Landriano letter (Lasry's table, extended).
- fr3045_f28_reading.md, fr3096_f91_reading.md: first passes, made in the visconti1528 session.
- fr3045_f28_tokens.txt, fr3096_f91_tokens.txt: glyph-by-glyph token files of the second passes (token=VALUE,
  VALUE? = sense open, ? = unread, [code]).
- fr3045_f28_final.md, fr3096_f91_final.md: second passes, retry passes, texts, gaps and counts.

## Key

Lasry's table as extended in ../visconti1528/NOTES.md, plus these rules found on these two letters:
- a bare Λ is a doubling mark (que[Λ]la = quella, ce[Λ]sarò = cessarò, a[Λ]sai = assai); the dotted Λ̇ is E;
- the sign written like 'far' is CHE, and also NTO (altrotanto, mancamento, quanto);
- ρ = F (fine, s[ρ]forcire); in "mai" (fr. 3096 L3) it reads M;
- θ is both D (veda, tarditate, perduta) and G (ogni, coligati, Puglia);
- q is H (hano, che, harà), and F in fr. 3096 (facio, fece, farà);
- y = N, and B in *Urbino* and *bono*; a small m = X once (espedienti); a large 7 = N once (mancano).

## Codes

- [48] (fr. 3096 L8, L17): probably Saint-Pol, the King's lieutenant ("cum l'andata di [48]"; fits "a casa de [48]"
  at Landriano). Not proved.
- [rr] (fr. 3096 L3, L9; fr. 3045 l.1, l.14, l.15): in fr. 3096 a French agent doing "l'oficio de vostro bono
  servitore" with Urbino and the proveditor; in fr. 3045 it reads well as "nova" (news). Tentative in both.
- [qq] (fr. 3045 l.2, l.16) and [42] (fr. 3045 l.1): unread.
- [ep] (fr. 3045 l.19), the peu of the Landriano letter: probably the King ("per servicio di [ep]").
- No key list of the codes survives in Lasry, Tomokiyo or the siblings.

## Letter 1: fr. 3045 f.28, to Angelo Bolano, Alessandria, 15 Oct 1528

Bolano. [42] Solo ve dà questa [rr]: Savona che è stata socorsa, per la tarditate dil mondo; dico che lui(!) proveda
a tuto [qq], altramente tuto irà sempre male, de l'andata de Montigia per intrare in Savona; sep[a]r[at]ione(?) sono
causa si questo capo è stato de la reputacione in fo[u]ra, come batale perduta: ogniuno voleva andare ale stancie,
ch'era a disperare li coligati, quali poco mancano eserlo, et pur al(?) tuto tanto agio, dito, trovando espedienti
che la cosa, che disperata, lo a(?) nocamento se harà cum Urbino; et se vederà reconciare almanco male cosa durisima.
Tuti li aventureri partiti per loro poltronia et ingani de loro capitanei, quanto(?) ci è(?) uno soldo, il che causa
che Italiani che le hano [rr] li denari de nansi sono in Puglia. Designati qua(?) [rr] se mandava in as[.]sedio(?)
[..] havese(?) rimostrato la ruina [qq]; li lance che ne [.]convengano sono pochi, et serano assai tardi, e a(?) penso
chi andrano paga gionti a [..]npiano(?); Dio scia come sono malo contenti per servicio di [ep], che obsante (=
obstante) ogni mio mal tratamento, *[clear]* che sarà la fine de la mia, cum ricomandarme ala sua bona gra[tia]. Da
Alexandria ali XV de ottobre 1528.

(!) "lui": the dotted p occurs only here and takes U from sense alone, like m = X in "espedienti". Both "loro" in l.11-12 are
written LO-R-R-O, with a doubled R; both R values standard.

English: the only news is that Savona has been relieved, "for the slowness of the world"; he says someone should
provide for everything [qq], or things will keep going badly. He mentions the expedition of "Montigia" (probably René
de Montejean) to get into Savona, and says divisions have cost this command its reputation abroad: "like a lost
battle, everyone wanted to go into winter quarters". The allies are near despair; measures with Urbino may patch
things up. The adventurer infantry have left through their captains' cowardice and deceit, since hardly a soldo is
paid; the advance money is "in Puglia" (with the wreck of Lautrec's army). The lances are few and will come late. God
knows how discontented the men are in the service of [ep] (the King), "which, despite all my ill treatment, will be
my end".

## Letter 2: fr. 3096 f.91r, to Francis I, pieve de Locate, 15 June 1529

*Syre: Sapendo* il timore hano Venetiani di la pace, principalmente per non esere astreti contra il Turco, il che mai
farano, [rr] heri cum il duca d'Urbino et providitore fece l'oficio de vostro bono servitore, in asecurar lei che mai
Vostra Maiestà abandonerà la sua Signoria, et altrotanto dise dil duca di Milano, il quala [cum] gran pena mai si
asecurerà, etiam cum l'andata di [48]. Manco li doi signori, prometo quella, rimasero asai satisfati(?). [rr] dirò
bene ch'io facio de le pratiche da me a bono proposito, de le quale mai cessarò s[e]in che viva, né vogli no tacere
che fuo [......](?) [cherì](?) in consiglio paresse, che se fuose concluso de provare de s[ρ]forcire Milano. Mia
opinione è che fu(?) li farà per loro mancamento, ponendo a campo a tutte hore dificultate per le [..] quale durano,
che noi seiamo quelli dicano de prima. De non farsi il che, non li andarà: fato se [48] ne(?) crede com[e](?) [se
terrò](?) farà, et il tuto, Sire, è a uno fine non bono.
*[clear] Syre, io suplico V[ost]ra M[aes]tà cum tuto il core mio che me facia pagare in mane del mio li mei duoy
quarteri, ne puosso piu viuere, per la fede et sacramento li porto et debio, che sarà la fine, cum pregare Dio che
dona a V[ost]ra M[aes]tà buona et longa vitta. Datum in campo in la pieve de Loccate ali XV de Giugno M D XXIX.
Le vostre humile et obeyent servitor et subject Galeazo Vesconte.*

English: the Venetians fear the peace, above all being bound against the Turk, "which they will never do". Yesterday
[rr] did the office of the King's good servant with the Duke of Urbino and the proveditor, assuring them the King
will never abandon the Signoria, and said as much of the Duke of Milan, who will hardly ever feel secure, even with
the departure of [48]. The two lords were satisfied. [rr] will report well of Visconti's negotiations, which he will
never stop while he lives. He urged in council that the army should try to force Milan; the others will fail through
their own shortcomings, raising difficulties at every hour. "The whole thing, Sire, is heading to no good end." In
clear he begs the King to have his two quarters' pay sent: he can no longer live. Written six days before Saint-Pol's
defeat at Landriano (21 June 1529).

## Counts (script over the token files; codes counted per written glyph in fr. 3045, per group in fr. 3096)

| letter | glyphs | read as sense | sense open | unread | code |
|---|---|---|---|---|---|
| fr. 3045 f.28 (R4230) | 778 | 741 (95.2%) | 19 | 5 | 13 |
| fr. 3096 f.91 (R4256) | 699 | 667 (95.4%) | 24 | 4 | 4 |
| both | 1477 | 1408 (95.3%) | 43 | 9 | 17 |

## Verification v8, 23 Oct 2026

The sweep's 0.59 scored `fr3045_f28_reading.md`, the line-by-line first pass. The running text rewritten with the
push-pass readings of `fr3045_f28_final.md` (**`fr3045_f28_v2_reading.md`**) scores **0.778** on explicit holes (14/18),
0.278 plain (1528 Lombard spelling), hole rate 0.111. **Keeps read, marginal**: ll. 8-9 (*et pur al tuto ... cum
Urbino*), the *quanto ci è* clause and ll. 14-15 (*Designati ... as[?]sedio*) do not build; the rest does. `reading`
points at the new file.

## Read share over cipher words only (16 Nov 2026): fr. 3096 f. 91

README Conventions now count the read share over the words written in cipher, holes by words, sure words only. The
recorded 0.964 had been measured on the first-pass reading `fr3096_f91_reading.md`, which the second pass
(`fr3096_f91_final.md`, every line redone) supersedes; the fixed tool, cutting that file's notes, gave 0.948.
Recounted by hand on the "Italian text" section of `fr3096_f91_final.md`, whose clear parts are in italics ("Syre:
Sapendo" and the close) and are left out, as is the editorial line "(The clear close is kept ...)" under it:

- f. 91: 0.964 -> **0.897** (156 of 174 cipher words). **Read -> read in part.**
- Holes (18): the codes [rr] twice and [48] twice (no key survives; 48 is probably Saint-Pol, not proved); the
  supplied [cum]; s[e]in; né[Λ?] and se[Λ?], each a word with an unread sign; [......](?) and [cherì](?) in L12;
  s[ρ]forcire; the overbarred [..] before "quale"; com[e](?); [se terrò](?) as two words; and the doubtful
  satisfati(?), fu(?) and ne(?).
- The glyph count, 667 of 699 signs (95.4%), is a share of signs and stays as it was; fraction_read (signs, 0.953)
  is unchanged, and so is the class: both letters are now read in part.
- Measure declaration: `reading: fr3096_f91_final.md`, `reading_section: Italian text`, `clear_markup: *`. The tool
  gives 0.886 with them: it counts the editorial line under the text as 19 read words and scores a doubt mark after a
  bracket, [x](?), as two holes. The hand count is the figure of record.

## Read share over cipher words only (16 Nov 2026): fr. 3045 f. 28

After the claims review: the letter to Bolano had kept its 24 Oct figure (0.889), measured over the whole reading.
`fr3045_f28_v2_reading.md` now marks its clear words in ⟨ ⟩ (markup only, no word changed): "Bolano." at the head
and the close from "sarà la fine" on, the clear 21st line of `fr3045_f28_reading.md`. Recounted over the cipher words:

- f. 28: 0.889 -> **0.883** (158 of 179 cipher words); read in part already.
- Holes (21): the codes [42], [rr] three times, [qq] twice and [ep]; sep[a]r[at]ione (supplied letters, one word);
  [?al], [?a] twice, [?quanto] [?ci] [?è], [?qua], as[?]sedio, the bare [?] twice, [?havese], [?]convengano; and
  "lui", whose dotted p is taken as U from sense alone (a judgement call, so not a sure word). The doubled-R "loro"
  is a spelling and counts as read.
- Measure declaration: `clear_markup: ⟨⟩`. The tool also gives 0.883, by another route: it counts sep[a]r[at]ione as
  two holes and "lui" as read.

## Remaining gaps
- fr. 3045 l.18 place name "[ιn]npiano" (7 glyphs) - blocker: too-short; one-off place name; enhanced crop reads "ι n f o ψ L y n"; Serravalle, Novi, Gavi, Ovada, Acqui, Castelpiano and the Scrivia plain checked, none fits
- fr. 3045 l.15 "as[.]sedio ... havese" stretch (about 9 glyphs) - blocker: too-short; values known, the start does not parse, occurs only here; accented á seen on enhancement, "assedio" would need a transposition
- fr. 3045 scattered single signs: l.2 the dotted p of "lui" (U from sense only), l.4 "sep[a]r", l.5 the u of "fo[u]ra", l.8 "pur al", l.9 "lo a", l.16 stray ∂, l.17 "a penso" - blocker: too-short; each a one-off value or sense in a secure context
- fr. 3096 L12 "[.]sante ... cherì" and L18 "se terrò" stretches - blocker: too-short; values known, the phrases do not resolve and occur only here
- codes [48], [rr], [qq], [42], [ep] - blocker: no-key-material; numbered nomenclator, no key list survives in Lasry, Tomokiyo or the siblings

## Escalation
- [x] siblings: the Landriano letter visconti1528 (fr. 3034 f.154) read with the same key; each letter checked against the other (the doubling mark and far=NTO found on fr. 3096 and applied to fr. 3045: assai, quanto ci è)
- [x] clear-pages: the address leaf of fr. 3045 (view 55) and the clear close of fr. 3096 carry no decipherment
- [x] known-keys: Lasry's Visconti table (the base key) and its visconti1528 extension
- [x] print: Tomokiyo GL.htm (key only); web search for an edition of either letter, 22 Sept 2026: none found
- [x] key-rebuild: key extended (bare Λ doubling mark, far = CHE/NTO, ρ = F, θ = D and G, q = H and F, y = N/B)
- [x] retry: two passes on fr. 3045 (2-3x crops of l.5, l.15, l.18, l.20; then the sibling rules): 708 -> 715 glyphs
- [x] retry (push pass, 22 Sept 2026, fr3045_f28_final.md "## Push pass"): sibling value y = B and phrase reading: "come batale perduta, ogniuno voleva andare ale stancie" (l.5-6), "che obsante ogni mio mal tratamento" (l.20), "lorro" = loro (l.11-12), "dico che lui proveda" (l.2, dotted p = U from sense only, flagged): 715 -> 741 of 778 (95.2%)
- [x] enhancement: autocontrast and unsharp mask at 1.6x on l.2, 4, 15, 16, 17, 18: á in l.15, l.18 letters "ι n f o ψ L y n"; no reading changed
- [x] print (second search, 22 Sept 2026): web search for the Bolano letters, the infantry pay and Savona 1528 context (Doria's defection, Saint-Pol at Alessandria); no edition, nothing pins a reading
- [x] Lombard forms: fora = "in fuora", obsante = obstante with T dropped (as in sep[a]r[at]ione), lorro, nansi = dinanzi; "ognisanti" and several place names tested and rejected
- [x] retry (23 Oct 2026, v8): f. 28 running text rewritten with the push-pass readings and rescored (0.778); keeps read
