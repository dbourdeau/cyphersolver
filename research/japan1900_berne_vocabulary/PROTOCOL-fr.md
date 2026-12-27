# Berne 1894 et le code de la légation japonaise, Pékin 1900 : protocole (écrit le 27/12/2026 avant toute recherche d'un mot de code dans la liste)

Livre : Vocabulaire officiel pour la rédaction des télégrammes en langage convenu, Berne 1894 (copie privée, SHA-256 3286f8e2…7c4f2b). Liste : `liste.tsv`, tirée de la couche texte (pdftotext -bbox) par `extrait.py` : rang = (page-1)*300 + colonne*60 + ligne, mots non numérotés compris. Déjà mesuré : 256 627 mots placés sur 256 740 cases, 99,80 % dans l'ordre alphabétique. Aucun mot de code n'a encore été cherché dans la liste.
Normalisation : minuscules, accents retirés, lettres a-z seules (le livre écrit déjà ä = ae).

## Groupes
- **G1 (test)** : mots de code distincts de la partie ordonnée de George Lasry (japon-clairs/PRIVE-table-lasry.txt, 316 lignes).
- Descriptifs, sans critère : G2 = autres mots de code des images 597 et 611 ; G3 = mots des 8 fiches vers Tientsin (essai 10, autre code) ; G4 = 15 mots du code C de la banque russo-chinoise (essai 8, protocole D).

## Test 1, présence
Compte : mots de G1 présents à l'identique dans la liste.
- Témoin W1 : 200 tirages où chaque mot de G1 a une voyelle changée au hasard (graine 1894).
- Témoin W2 : 200 tirages d'autant de mots réels de même longueur, un tiers de chaque source : anglais (/usr/share/dict/web2), français (dict_fr.txt de sartine1775), latin (LEXIQUE-LATIN.txt de camerarius-haye-1630), graine 1895.
- **Réussite** : au moins 60 % de G1 présents ET au-dessus des 200 tirages W1 ET des 200 tirages W2. Sinon : « rien », arrêt après les comptes descriptifs.
- Une correspondance à une lettre près est comptée à part (pertes d'OCR), jamais dans le critère.

## Test 2, rang (seulement si test 1 réussit)
Triplets de mots de code consécutifs de G1 tous présents, valeurs anglaises strictement ordonnées (code croissant, anglais décroissant). f_berne = (R(b)-R(a))/(R(c)-R(a)) ; f_anglais = (E(A)-E(B))/(E(A)-E(C)), E = rang dans web2 (par bisection). Statistique : corrélation de Spearman.
- Témoins : 200 permutations de f_anglais (graine 1896) ; comparaison : même corrélation avec f_alpha, position des mots de code lus comme nombres en base 27.
- **Réussite** : rho au-dessus des 200 permutations ET rho_berne > rho_alpha.

## Test 3, placement tenu à l'écart (seulement si test 2 réussit)
Les 29 valeurs de japan1900_nishi_values/key_values.tsv (non vues par George, confirmées par le clair JACAR n° 44 ou par le sens). Pour chacune, position anglaise prédite par interpolation du rang Berne entre ses voisins de G1, contre le milieu de l'intervalle. **Réussite** : erreur plus petite dans au moins 60 % des cas et test du signe p < 0,05.

Pas de seuil changé après coup. Transcriptions et valeurs : George Lasry, ww1ciphers.com ; rien n'en est republié.
