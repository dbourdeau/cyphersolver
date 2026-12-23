# 0703: Monterrey to Villahermosa, Madrid, 3 July 1675 (Mss/2410 f. 235r-v): read with key v4, re-judged with key v5

Re-read with key v5 (21 Dec 2026, third Villahermosa round, lead agent Claude Opus 5.5; PROTOCOL_v9.md). Key v5 (`verification/key_v5.tsv`) passed held-out M10 (char 0.8505, best control 0.2497). As the protocol fixed, only the groups whose value differs between key v4 and key v5 were re-judged (`decryption/0703_keyv5.txt`); every other word is the key v4 reading below unchanged. Changed here: plain z = que is in key v5, so four «que»[supplied] become strict (235R l6, l9, l18, 236L l8). Not changed: 132 = dio in key v5 (medi in v4) leaves «medios» (235R l6) and «-medio» (235R l15) supplied as before; 236L l3 and l5 stay unread.

Draft reading by an AI agent (Claude Opus 5.5, the lead agent of the second 20 Dec 2026 follow-up), 20 Dec 2026. No person
has checked it, and no agent that did not make it. Input: the settled transcription `transcription/0703_cipher_settled.tsv`
(two readers: Y, a blind helper agent, pivot; L, the lead agent, shapes only; 40 places differed, 6 changed on the image
under a rule stamped before the comparison, `transcription/0703_decisions.tsv`; settled file stamped before the first
decode), decoded with key v4 unchanged (`verification/key_v4.tsv`): `decryption/0703_keyv4.txt`. No contemporary clear
of this letter is known (the Inventario, VII, Mss/2410 no. 70: "en cifra, y con noticias concernientes al sitio de
Oran"). Applying a frozen key unchanged is a decode share, not a held-out test.

| groups | in key v4 | not in key v4 |
|---|---|---|
| 575 | 560 (0.97) | 15 |

Conventions as in `0814_keyv4_reading.md`: plain words = the key v4 values of the settled groups, joined into words by
the reader; «word»[...] = word with a departure (`disp`: the settled group (pivot Y) not followed, the other reader's
group taken; `emend`: a key value changed; `supplied`: a value or letters from context); `[?: ...]` = unread. Spelling as
the key gives it. A word broken at a line end counts once per half. "ue" from code 194 is V.E. (194 = ue in all 20 of its
training alignments).

Code 80 (key v4 "on"; in training on 6, ia 5, xa 4) reads "xa" four times here (dexan, dexarse, dexar, and once
unread); each is an emendation and a hole.

{clear, 235R l1-5: Madrid à 3 de Julio 1675. Amigo y S.or mio. Solo hallo de consuelo en su Carta de V.E. de 12 del passado escrita en Louayna, las noticias que me trae de la salud de V.E. pues las demas, y particularmente la}


Note of 21 Dec 2026 (sixth Villahermosa round, lead agent Claude Opus 5.5): reader disputes re-settled by a fresh third blind call (reader T, a helper AI agent, fifth round; rule stamped 21 Dec 2026 21:01:12 UTC: a call settles a place when it equals one of the two readings). Where it settled a place to the reading a word was built from, and the dispute was the word's only departure, the word is now plain (`reading/third_calls_2026-12-21.tsv`).

**235R l6** gran falta de «medios»[supplied: os; 132 = medi, key values capped at four letters] en que V.E. estaua que

**235R l7** es la [?: qux, r, 1: qux and r not in key, 1 = l] causa de todos los males

**235R l8** me «dexan»[emend: 80 on→xa] tan sin aliento que aseguro a

**235R l9** V.E. que al passo que «considero»[emend: bex + gives "nsi" and a null; in training bex aligned cons/dera and + dero; co supplied] y conozco la ca-

**235R l10** -lidad de «sus»[supplied: s] ahogos le «compadezco»[emend: ho→co, last group]

**235R l11** en ellos muy a proporcion de las grande-

**235R l12** -s consequencias que a todas luces en-

**235R l13** -cierra una que de tan dificil cura-

**235R l14** -cion que no ueo a nadie pensar en el re-

**235R l15** «-medio»[supplied: o; 132 = medi] y ya yo estoy «vencido»[emend: co→ci] en la [?: rca] de «mis»[emend: 80? (reader Y; reader L 20) read s]

**235R l16** representaciones por lo poco que se ati-

**235R l17** -enden y la facilidad con que se consu-

**235R l18** -elan en la mas leue esperanza que les pro-

**235R l19** -pone su «imaginacion»[supplied: nacion; 144 not in key] «del»[supplied: cux not in key] caudal de «las»[supplied: s] «fuer-»[emend: que→fue; with rca and the s of l20]

**235R l20** «-ças»[second half of fuerças] que «tienen»[supplied: final en; a null of key v4 stands here] los aliados sin «dexarse»[emend: 48 do→de; 80 on→xa]

**235R l21** persuadir a que «consideren»[emend: bex + as at l9, final n; reading uncertain; a struck group ~em follows] como ellos so-

**235R l22** «-n»[emend: 2 = m read n] y como los tenemos «quando»[supplied: qu; gum = ando (in training ando 3, qua 1)] no les cum-

**235R l23** «-plimos»[emend: po→mo] los «subsidios»[emend: mo→b] y cada uno de por

**235R l24** si cuydara «primero»[emend: s→p] de guardar su ca-

**235R l25** «-sa»[emend: ca→sa] o a lo menos de no «dexar»[emend: 80 on→xa] la muy desa-

**235R l26** -brigada «antes»[emend: de→te] que de mirar por la nuestra

**236L l1** tan desacreditada de todas maneras que

**236L l2** [?: 1948 not in key (reader L: 19 48)] mucho pueda V.E. conseguir el traer [?: e-]

**236L l3** [?: n gu n eman (201?, under show-through)] a esos payses «donde»[emend: 48 do→de] la [?: 121 not in key, plain z, co-]

**236L l4** [?: n go za do do] en ellos los ha reducido a [?: e-]

**236L l5** [?: hau, plain z] dado sustancia que satisfaga la

**236L l6** menor parte de su «amunicion»[emend: ui→uni] y {clear: sobre el continuado trabajo de la perdida de Messina}

**236L l8** y la mala disposicion que ay de recu-

**236L l9** -perarla {clear: Ha sobreuenido aora el sitio que han puesto los Moros a Oran ... Todo esto se lo refiero à V.E. paraque}

**236L l21** no haga ca-

**236L l22** -pital grande «de»[supplied: a null of key v4 stands here] los socorros de «aqui»[emend: que→qui]

**236L l23** que es «menester»[emend: re→te] ingeniarse con lo de [?: c-]

**236L l24** [?: struck ~70, la m] «consolarse»[emend: se→so] V.E. mucho con que «ti-»[emend: the last group, 1?, partly visible at the gutter, read e]

**236L l25** -ne «uastantes»[disp: chose L (30 = s); Y 80? = on] descargos en su «ju-»[supplied: 8?, a partly visible group at the gutter]

**236L l26** -stificacion {clear: y que yo los fortifico todos los dias por ser solo en lo que quedo seruir à V.Exa. ...}

## Where the cipher breaks down
Three stretches resist: the opening of f. 235v (l2-l5: "1948", "n gu n eman", "121 z co n go za do do", "e hau z"),
where the recto's large initials show through and two groups are uncertain; "la rca de mi" (235R l15); and "c ~70 la m"
(236L l23-24). Plain z (not barred) stands where "que" is needed five times; the key knows only the barred ~z.

## English summary
The great lack of means in which Your Excellency finds himself is the [one] cause of all the ills, and leaves Monterrey
without breath; the more he considers the quality of Villahermosa's straits, the more he pities him, given the great
consequences they hold. It is an ill so hard to cure that he sees no one thinking of the remedy; he is worn out by his
representations, so little are they heeded, and by the ease with which people console themselves with the faintest hope
their imagination offers of the allies' strength, without letting themselves be persuaded to consider what the allies
are and how we keep them when we do not pay them the subsidies; each will look first to his own house, or at least will
not leave it unprotected, rather than look to ours, so discredited in every way, that [...] Your Excellency can hardly
bring [...] to those countries, which [...] has reduced to [...] giving substance to satisfy the least part of their
munition; and [on the continued loss of Messina] the bad disposition there is to recover it. [In clear: the Moors'
siege of Oran.] So that Your Excellency should not count much on help from here, one must make shift with [...]; Your
Excellency may console himself that he has ample discharge in his justification. [In clear: he fortifies himself daily.]
