# PREREG-690 — le chiffre de la lettre du 8 mars 1774 (NA 1.02.20 inv. 690) est-il le livre de Weiler (inv. 686, 1775) ?

Rédigé le 8 décembre 2026, AVANT toute transcription des groupes et des gloses et avant toute comparaison.

## Ce qui a été vu avant ce gel (déclaré)
- Les 120 vues de l'inv. 690 en planches-contact réduites (six vues par planche). Seules v0110 et v0111 portent des groupes chiffrés :
  feuille volante, lettre de La Haye du 8 mars 1774 reçue à Péra le 8 avril, groupes de un à trois chiffres séparés par des points,
  gloses au-dessus. À cette échelle aucun groupe ni glose n'a été lu ni rapproché du livre ; impression seulement : nombres ≤ 999,
  pas de marque suscrite visible (non vérifié).
- Du livre 686 : sa description (686/IDENTIFICATION.md) et le format de la table 686/LIVRE-686.tsv (5 686 lignes ; séries < 500-999 et 1-108,
  aucune, ~, ", +, ° de 1 à 999). sha256 de la table = 2a7cc6a2546bf7f1aa04907dfb2487ba7017eb497e8810f292d8c61786984c60
  (identique au gel GEL-686-livre-v2 du 7/12). La table ne sera pas modifiée.

## Données
- Transcription à faire après ce gel : `transcriptions/C690-v0110.txt` et `C690-v0111.txt`, format `code<TAB>glose`, deux passes, puis gel
  et horodatage AVANT la mesure. Code = nombre + marque suscrite si elle est vue (< ~ " + °) ; sans marque = série « aucune » du livre.
  « ? » dans le code ou dans la glose = douteux, écarté. Une glose n'est rattachée à un groupe que si elle se tient au-dessus de ce seul
  groupe ; un mot glosé au-dessus de plusieurs groupes sans découpe visible est noté sur le premier groupe avec « ? » (écarté) ou, si la
  découpe en syllabes est visible, réparti groupe par groupe.
- Normalisation des deux côtés (script) : minuscules, sans accents, ij = y, lettres seules ; côté livre : annotations entre parenthèses et
  mention finale F / D retirées ; case « (vide) » = non comparable.

## Mesure (une seule exécution, script `mesure_690.py` figé avec ce texte)
- Couple comparable : code et glose lisibles ET case du livre 686 non vide pour ce nombre dans la série désignée par la marque.
- part = couples dont le mot du livre est identique à la glose / couples comparables.
- Témoin : même mesure avec la table décalée de k codes (k = 1 … 50) dans la même série ; on rapporte q99, max, moyenne.
- Corrélation de rang (Spearman) entre le nombre du code et le rang alphabétique de la glose, sur tous les couples lisibles.

## Barres (fixées)
- INDÉTERMINÉ si moins de 20 couples comparables.
- MÊME TABLE si part ≥ 0,80 (et ≥ 20 couples comparables).
- AUTRE ÉDITION DU MÊME DICTIONNAIRE si corrélation de rang ≥ 0,9 et part < 0,5.
- AUTRE CODE sinon.

## Réserves écrites d'avance
- La structure connue du livre 686 (cinq colonnes parallèles reprenant la même tranche d'alphabet, six séries) fait qu'une corrélation
  de rang ≥ 0,9 est peu probable même pour un livre de la même famille : le verdict « autre édition » est donc difficile à atteindre par
  cette barre. Je l'applique telle quelle. Le script imprime en plus des indicateurs DESCRIPTIFS, sans effet sur le verdict : lecture des
  codes sans marque dans chacune des six séries ; gloses présentes quelque part dans le livre ; gloses présentes à ± 20 du code.
- Si les marques existent sur l'original mais ne se voient pas à 1 000 px, la mesure principale (série « aucune ») sous-estime la part ;
  l'indicateur par série le montrera, sans changer le verdict.
- Une part entre 0,5 et 0,8 donne « AUTRE CODE » par la barre ; elle sera signalée comme zone grise dans le bilan.
- Lecture par IA seule sur vues de 1 000 px, sans relecture humaine.
