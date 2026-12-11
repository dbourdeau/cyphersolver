# Table v2 du chiffre Van Haeften (Vienne, 1798) — N° 29 à 34

Matériau : `chiffre/CHIFFRE-N29…N33.txt`, `clairs/CLAIR-N29…N33.txt`, `chiffre-ecart/CHIFFRE-N34.txt`, `clairs/ECART/CLAIR-N34.txt`, leurs notes, et la v1 (`table/`). Aucune image, aucun réseau. Rien n'a été modifié hors de `table-v2/`. Scripts de travail : `[private scratch folder, path withheld]/` (`n34.txt` = alignement du N° 34 groupe par groupe ; `over.txt` = révisions des lignes v1 ; `build.py` = génération).

**Le N° 34 a servi à construire cette table : elle n'a plus de dépêche tenue à l'écart.** Toute mesure de la v2 sur le N° 34 est en échantillon et ne valide rien.

## 1. Comptes

| Statut | v1 | v2 |
|---|---|---|
| sûr | 367 | 439 |
| probable | 319 | 369 |
| nul | 31 | 36 |
| inconnu | 46 | 15 |
| Total | 763 | 859 |

96 jetons nouveaux viennent du N° 34 (39 sûr, 54 probable, 3 nul). 88 lignes de la v1 changent (`CHANGEMENTS-v1-v2.tsv`) : 29 inconnus résolus, 2 inconnus classés nuls, 20 probables confirmés et promus, 31 probables corrigés (dont 11 promus), 6 `sûr` modifiés.

Règle des statuts : celle de la v1. `sûr` = au moins deux occurrences cohérentes en contextes différents, ou une occurrence unique serrée entre deux voisins eux-mêmes `sûr` et appuyés sur au moins deux occurrences (mention « unique, entre deux ancres répétées »). Aucun `sûr` par la structure seule. Deux durcissements par rapport à la v1 : un jeton vu plusieurs fois **dans le même mot** reste `probable` (`443"`, `215"`, `974-`, `584"`) ; un jeton dont le découpage est arbitraire reste `probable` même entre deux ancres.

## 2. Alignement du N° 34

277 groupes (11 lignes + 15 lignes). Quatre nuls en tête (`367° 499° 185- 259-`), un en queue (`72`, après le point `846`). `259-` est le dernier nul avant le texte dans trois dépêches (N° 29, 31, 34) et `499°` figure dans deux zones initiales (N° 33, 34).

Le texte suit le clair de près. Sur 277 groupes : 205 `sûr`, 66 `probable` expliqués, 1 inexpliqué (`921"`, avant le point final), 5 nuls. Décodage : `DECODE-N34.txt`.

Écarts entre chiffre et clair dans le N° 34 :
- « de » non chiffré devant Graaf, Koning ; « van » non chiffré dans « Koning [van] Pruissen » (`670- 518+`) ; « den » absent de « door [den] weg ».
- « gevolglyk » = `281- 530- 161"` (gevolg-e-lijk) ; « onverzetlyk » = `405" 153+ 954 36+ 161"` (onver-ze-t-te-lijk) ; « geener hande » = `340- 227- 698- 907-` (geen-der han-de) ; « beloofd » = `280" 929- 907-` (be-loof-de) ; « Fransch » = `182- 374-` (fransch-e) ; « belangen » = `382° 55-`, où `55-` valait « ens » dans le N° 29.
- « zo doende hy » : un seul groupe (`13+`) avant `883` hij.
- « Sort » = `290" 489" 442-` (s-o-?) : voir § 5.

## 3. Fiabilité de la v1 mesurée par le N° 34

- 95 jetons `sûr` de la v1 reparaissent dans le N° 34 (131 occurrences sur 277 groupes).
- **89 confirmés** tels quels (123 occurrences).
- **6 modifiés** (8 occurrences), soit 6,3 % des jetons revus :
  - `568` « voortduuren » → « voort » : **contredit** (N° 34 voort-gaan ; valeur v1 trop longue, tirée d'une seule occurrence « entre deux ancres »).
  - `55-` « ens » : **contredit d'une lettre** (le clair demande « en ») ; valeur gardée, statut ramené à `probable`.
  - `443"` « zul » → « z », `215"` « len » → « u » : **redécoupés** et ramenés à `probable`. « zullen » est écrit quatre fois en quatre groupes, sous trois formes (`443" 215" 985- 920-`, `443" 215" 132" 584"`, `931° 706° 710° 83-`). La v1 lisait les deux premiers groupes « zul-len » et laissait les deux suivants sans valeur. `706°` revient dans effect-u-eeren (N° 33), d'où z-u-l-en. Ce découpage n'est pas prouvé.
  - `222+` « russische » → « russi » : **redécoupé** (toujours suivi de `332+` sche, que la v1 lisait « oost »).
  - `182-` « fransche » → « fransch » : désinence seulement.
- **272 jetons `sûr` de la v1 ne reparaissent pas** dans le N° 34 : non revus par lui, aucun n'a changé.
- `sûr` v1 conservés mais tendus dans le N° 34 : `227-` der (geen-der), `374-` e (fransch-e, le clair n'a pas de e), `36+` te (onverzet-te-lijk), `507` van den (clair « van de »), `954` d pour t.
- Sur les 40 occurrences de valeurs `probable` v1 dans le N° 34 (33 jetons) : 20 jetons confirmés, 12 corrigés (`511"`, `63`, `340-`, `525-`, `76-`, `515+`, `332+`, `846°`, `349`, `985-`, `850`, `706°`, `483°` — soit 13 avec `483°`), `921"` inexpliqué. Environ un `probable` v1 sur trois était faux ou mal découpé.

**Erreur de décompte dans la mesure gelée (signalée, non corrigée).** `validation/mesure_vh.py` compte comme groupes les mots des commentaires placés en fin de ligne dans `CHIFFRE-N34.txt` : 374 « groupes » au lieu de 277. La couverture publiée (0,358 = 134/374) correspond à 131/277 = **0,473** sur les groupes réels ; « 193 absents » correspond à 99. Le score change peu (0,957 au lieu de 0,948 sur un fichier sans commentaires). La barre de 0,50 n'est pas atteinte dans les deux cas. Les notes du chiffre annonçaient bien 277 groupes.

## 4. Couverture en échantillon (v2)

| Dépêche | Groupes | Sûr | Sûr + probable | Part sûre | v1 (part sûre) |
|---|---|---|---|---|---|
| N° 29 | 212 | 146 | 198 | 68,9 % | 66,5 % |
| N° 30 | 229 | 169 | 225 | 73,8 % | 70,7 % |
| N° 31 | 283 | 200 | 272 | 70,7 % | 66,8 % |
| N° 32 | 268 | 178 | 255 | 66,4 % | 63,4 % |
| N° 33 | 314 | 220 | 304 | 70,1 % | 66,9 % |
| N° 34 | 277 | 205 | 272 | 74,0 % | 47,3 % (hors échantillon) |
| Total | 1 583 | 1 118 | 1 526 | 70,6 % | |

Indication pour une dépêche neuve : sur le N° 34, la v1 couvrait 47 % des groupes en `sûr` et 62 % en `sûr` + `probable` ; 99 groupes sur 277 (36 %) portaient un jeton jamais vu. Avec 859 jetons au lieu de 763, la v2 fera un peu mieux, sans doute pas plus de 50 à 55 % en `sûr`. `STRUCTURE.md` sert à encadrer le reste.

## 5. Erreurs probables de transcription du chiffre (fichiers non modifiés)

Nouvelles, N° 34 :
- v0389 L11 `442-` dans « Sort » (s-o-?-van) : `442"` vaut « t » (`sûr`), et « r/t » n'a pas sa place dans la table `-` entre goed et hadden. Marque à relire (`"` ?), ou r omis par le chiffreur.
- v0389 L15 `921"?` (marque abîmée) : aucun mot du clair ne lui correspond, entre « neemen » et le point. Nul de fin, ou marque `°`.
- v0388 L09 `846°` (ne-go-tia-**teur**-s) ne s'accorde pas avec N° 33 L19 `846°` (« Keur-Trier »). L'une des deux lectures est à revoir, ou la valeur est « eur ».
- v0388 L10 `617-` « hen » et N° 32 L21 `692-` « hen » : deux homophones possibles, mais `617-` est hors de l'ordre.
- Jetons `?` de la transcription : `140"?` (ver), `281-?` (gevolg), `331°?` (te), `831-?` (en) donnent tous la valeur attendue ; ces lectures sont confirmées par le sens.

Héritées de la v1, toujours ouvertes :
- N° 33 L15 `859°` (het partout, « op » ici) ; N° 33 L23 `968"` (de partout, « u » ici).
- N° 33 L05 `189 889" 995" 271` pour « pretensien » : non résolu.
- N° 33 L01 `662- 309- 749-` (« -keld » de enkeld) : `749-` vaut « fer » dans Ferdinand.
- N° 29 L17 `903-` entre « oogenblik » et « van ».
- N° 30 L02-03 `282 271 813" 339-` pour « geduurende » : non résolu.
- Table `+` : `540+`, `884+`, `959+` sont les seuls jetons au-dessus de 522 ; marques à vérifier.

Résolues par le N° 34 (ce n'étaient pas des fautes) :
- N° 33 L11 `985- 920-` après « zul-len » : ce sont les troisième et quatrième groupes de « zullen ».
- N° 32 L09 `155°` contre N° 33 L25 `155°` : même valeur « beide » (« van beiden », « Beide deze objecten »).
- N° 32 L08 `132"` laissé inconnu (« furneeren ») : troisième groupe de « zullen » ; furneeren = `479- 873-`.

## 6. Doutes restants

**Découpages non prouvés** (tous `probable`) :
- « zullen » = z-u-l-en : `443"`/`931°` z, `215"`/`706°` u, `985-`/`132"`/`710°` l, `920-`/`584"`/`83-` en/n. Seule certitude : quatre groupes, le dernier « en ». `985-` vaut l ou el (Napels).
- « meen ik mij daarom » = `780° 927° 84- 929° 754°` : me-en-ik-mij-daarom, ou meen-ik-mij-daar-om.
- « laatstgemelde gedeelte » = `914- 338- 961° 6-`.
- « Negotiateurs » = `974- 434" 218° 846° 855°` ; « Repnin » = `973" 821" 353 201` ; « Uw » = `970- 904` ; « Coalitie » = `729° 631° 810-` ; « interessant » = `729- 287°` ; « met de rust » = `195 274 285`.
- N° 33 « om de door den » = `483° 76- 26- 404°` : `483°` om et `76-` de sont `sûr` ; le partage door / den entre `26-` et `404°` ne l'est pas.
- N° 32 « niet dan als een declaratie van Oorlog zou » = `676° 935° 355° 534° 13-` : `355°` als et `534°` declaratie par la place ; `935°` et `13-` incertains ; « van Oorlog » n'a pas de groupe.
- N° 32 début : `389"` nul, `102"` men, `282"` heeft, `182"` mij ; N° 32 « Ik heb » (`172+ 781 641-`) non résolu ; `147+` pris pour une marque de début de phrase.
- N° 29 « straks naa zijn retour » = `389 967" 735" 744" 50 277 349 734"` : `349` zijn est `sûr`, le reste est faible ; `744"` reste inconnu (N° 33 « kreits »).

**Valeurs `probable` hors de l'ordre de leur table** (donc douteuses) : `218°` tia, `253°` indien een, `163°` aanbied, `552°` keur, `551°` fensif, `853°` hem, `852°` meele, `633°` ge, `709°` had, `712°` uit, `961°` deel, `615-` heid, `617-` hen, `698-` han, `749-` fer, `395-` aartshertog, `524-` vloot, `131-` naam, `442-`, `62"` overle, `434"` et `509"` go, `889"` ge, `919"` tensie, `921"` de prins, `50` na, `204` reuss, `371` geheim (`sûr` v1 par ancres, hors ordre), `374+` Frankrijk, `299+` Frankrijk (place d'un V).

**`sûr` fragiles** : ceux de la v1 (`272+`, `393+` avec ou sans « de », `968"`, `859°`, `442"`, `875` de/d, `789-` je/ie, `374-`, `791-`) ; plus, en v2 : `182-` fransch(e), `507` van de(n), `850` wijz(e), `670-` koning (avec « van » compris ?), `906` waarmede (« de » compris ?), `340-` geen, `789°` dien (double de `776°`), `299+` Frankrijk. Les 39 nouveaux `sûr` du N° 34 sont pour 36 d'entre eux des occurrences uniques entre deux ancres : c'est la catégorie où la v1 s'est trompée une fois (`568`).

**Nuls** : statut déduit de la position seulement. `616"` et `389"` sont classés nuls par élimination.

**Inconnus (15)** : `172+ 203" 282 287" 309- 339- 641- 705° 710 744" 757° 781 813" 995" 996`.

## 7. Fichiers

- `TABLE-VH-v2.tsv` — 859 lignes + en-tête. Justification : note v2, occurrences du N° 34 (« N34 g(rang) : avant | valeur | après »), puis justification v1 reprise telle quelle après « v1 : » (elle cite donc parfois d'anciennes valeurs).
- `DECODE-N34.txt` — même présentation que les décodages v1.
- `CHANGEMENTS-v1-v2.tsv` — 88 lignes, avec type et raison ; le compte des `sûr` contredits est en tête.
- `STRUCTURE.md` — tranches alphabétiques des cinq tables.
- `NOTES-TABLE-v2.md` — ce fichier.

Les décodages des N° 29 à 33 n'ont pas été régénérés (non demandés) ; ceux de `table/` restent ceux de la v1.
