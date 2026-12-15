# Letter 004: Erbach to Ludwig VI, undated [before 27 April 1666], reading

D 4 Nr. 248/3, image 004 (refilmed as 033). Two pages, almost wholly in cipher, with Latin frame words
(Primo ... Octavo; Hic quaeritur ...) and German clear passages. Deciphered with `key.txt` (the rhymed Lord's
Prayer) from `ct_004.txt`; the raw output is `decrypt_004.txt`, pair by pair in `reading.tsv`.

Conventions: deciphered text in plain type, clear text of the letter in *italics*. Letters the writer dropped are
added in [square brackets]; ⟨x⟩ marks a letter where he took a neighbouring cell of the key (the key gives
another letter; listed at the end). [X] = an ink blot or deletion in the manuscript. "..." = clear German not yet
transcribed from the microfilm (outside the cipher). Spelling as written (u/v and i/j as the key gives them).
Marks added 1 Dec 2026 (key replay, replay.py): ⟨x⟩ and [x] also cover letters the reading gives where the key
gives other letters or none: con⟨s⟩ci⟨ent⟩iam (the ⟨e⟩ ⟨t⟩ marks were beside the slips, now widened), cons⟨il⟩iis,
⟨e⟩t (2,12 r), so[ll] (the key gives sol), subditoru[m] (the key gives subditorurum), befa[h]ren (the key gives
befaren). No letter of the reading was changed.

## Reading

### Page 1

*Desselbigen[?] Vorgedancken[?] fassen müssen, E. Hochf. Durchl. gehorsambst zu entdecken[?], und umb dero Hochf.
verständiges[?] Sentiment unterthänigst zu bitten. E. Hochf. Durchl. erinnern sich gnädigst, wie daß* inter nos
co⟨n⟩[X]ventum sit, *in dieser Sache ein jeder* secund⟨u⟩m con⟨s⟩ci⟨ent⟩iam reden und thun so[ll] er. *Diesem zufolge
so kann ich nicht lassen, schuldigst[?] herauß zu fahren[?] [..], so* aus folgende[n] urs[X]ache[n], nich[t] wie
sche[X]rts[X]s auch übers hertz zu b⟨r⟩ingen, die resolution [..]itum mit anzugehen enderen müssen.

*Primo;* obstat turbulentus statu[s] publicus.

*Secundo;* pericula [X: e]x bello elector[X]um *mihi proximo, & wofern es über[?] od[er][?] gleich Kriegs[?]heere &
partien[?] durchgehet[?], einer Verwüstung[?].*

*Tertio;* morb⟨u⟩s uxoris *quotidie crescens.*

*Quarto et praecipue;* fra[X: tri]s regimen *partim per conniventiam, partim per* veniam aetatis *jam jam
suscipientes.*

*Quinto; ex ipsorum* cons⟨il⟩iis iuvenilibus pericula *jamdum apparentia, jam quoad* salutem subdi⟨t⟩o[X: rum]
*quam meam domesticam.*

*Sexto:* subdi⟨t⟩orum *proinde praecipua et bona* in me fiducia.

*Septimo;* divisio *bonorum* cum fratribus [X] *& welches noch [..] [..] gegeben wird,*

### Page 2

*Octavo; & quod maximum est,* defectu⟨s⟩ fi⟨d⟩elita[X]tis consiliariorum. *Wann nun E. Hochf. Durchl. dieser 8.
Ihro[?] mit Erinnerung[?] eröffneten[?] Puncten mit Fleiß[?] nachdencken, werden Sie sie [..] [..] nicht, keine so
gahr geringe consideration finden, dan sie meines ermessens[?] wohl capabel sein, [..] manchem Compass[?] zu
verwirren[?]. Hic quaeritur; an rebus sic stantibus quidem* dominus, cui deus salutem ecclesie, subditoru[m] [ru]m,
domus et uxoris sue concredidit, sine lesione conscientie ⟨e⟩t offensione dei hec o⟨m⟩nia *possit* deserere,
mercenariorum *directioni* oves suas *submittere, ac sic* periculis *jamdum praevisis* exponere? *Ego quidem non
credo, sed tamen S.C. [margin: + per [lite]ras, nam [..] ver[eor] [..] li[ceat],] vestrae sententiam cordialem anxie
expecto. Mitt E. Hochf. Durchl. hatte es* gantz eine andere beschaf⟨f⟩enheit, dan sie sich *der obangeführten
dritten, 4ten, 5. 7. und 8ten Puncten* nit z⟨u⟩ befa[h]ren. *Nun E. Hochf. Durchl. will ich diesmahl nicht länger
beschwerlich sein, sondern solches schließlich dem Stande[?] des Höchsten[?] Gottes treulichst empfehlen, aber mich
Dero beharrlichen Gnaden unterthänigst befohlen, der beständig[?] außerste[?] biß in mein grab verharren werde zu
sein E. Hochf. Durchl. unterthänigst gehorsamster [blot] von[?] hertzen[?] Georg Ernst Graff zu Erbach.*

Clear text from `clear_text.md` (transcribed 27 Oct 2026 from the microfilm; [?] doubtful, [..] unread).

## Writer's slips (key value -> intended)

| where | pair | key gives | intended |
|---|---|---|---|
| p1.05 | 7,1 | l | n (co[n]ventum) |
| p1.06 | 7,5 | n | u (secundum) |
| p1.06 | 6,18 | n | s (conscientiam) |
| p1.07 | 6,14 | r | n (conscientiam) |
| p1.13 | 5,7 | d | r (bringen) |
| p1.22 | 5,14 | d | u (morbus) |
| p1.23 | 1,10 | l | i (fratris) |
| p1.27 | 5,10 | r | i (consiliis) |
| p1.30, p1.31 | 5,14 | d | t (subditorum, twice) |
| p2.01 | 3,1 | l | s (defectus) |
| p2.02 | 3,14 | u | d (fidelitatis) |
| p2.14 | 2,12 | r | e (conscientie et) |
| p2.15 | 1,15 | o | m (omnia) |
| p2.21 | 1,17 | m | f (beschaffenheit) |
| p2.23 | 6,22 | n | u (zu) |

Fifteen of the 571 pairs (2.6%): every one is a neighbouring letter of the key line or a near neighbour
(5,14 for 5,13/5,18; 6,18 for 6,17). The p1.13 reading "bringen" is the least certain of the emendations.
