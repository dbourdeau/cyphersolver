# PREREG pau-fourquevaux-1568 v2 — PROPOSITION, NON LANCÉE (02/12/2026, soir)
🔴 Décision réservée à Brice (« Fourquevaux v2 »). Rien n'est exécuté tant qu'il n'a pas dit oui. Ce texte est haché et horodaté pour fixer le protocole AVANT toute lecture de la portion de test.
Crédit : Musée national et domaine du château de Pau ; photographies B. Lécussan. Images privées (SPOF_2).

## Ce qui est déjà dépensé (jamais réutilisé comme test)
- p. 1 L01-L14 : entraînement v1 ; p. 1 L15-L30 : test v1 (accord 0,800, ÉCHEC au seuil 0,85). Ces lignes peuvent servir à l'ENTRAÎNEMENT v2, jamais au test.

## Portion neuve (test v2)
- **p. 1 L31 à la fin de la page** (≈ 9 lignes, ≈ 480 signes) **+ p. 2 en entier** (vue -bis 20261202_152255 ou _152332 de face ; ≈ 25 lignes, ≈ 1 200 signes). Total attendu ≫ 300 lettres. État au gel : jamais transcrites, jamais décodées ; vues seulement en vignette 1000 px (illisible) le 02/12 au soir pour identifier les pages.
- p. 3 : réserve pour une v3, non touchée.

## Étapes (dans cet ordre, chacune gelée par sha256 avant la suivante)
1. **Relevé aveugle v2** par un sous-agent (Opus) qui ne reçoit NI la clé, NI le clair, NI les fiches : p. 1 entière (vues -bis 152406 + 152544) et p. 2 (vue -bis de face). Inventaire plus fin imposé : séparer au moins ꝏ fermé / ꝏ à attaque montante (W / W'), ʒ seul / ʒ pointé, † / ‡, ∴ / ꞉, E (œ) / C+W. Sortie : transcription/RELEVE-V2.txt + SIGNES-V2.md, gelés (SHA256-RELEVE-V2.txt).
2. **Clé v2** construite sur p. 1 L01-L30 du relevé v2, alignée sur Douais 1897 n° LXXIII (texte déjà connu pour cette partie) → KEY-v2.json. Interdit : lire ou décoder p. 1 L31+ / p. 2.
3. **Référence** : REF-V2.txt = suite du texte imprimé de Douais à partir de « et pour ceste cause se tenoit desarmé » (fin du test v1 = « …la tranquillité qui y estoit ») jusqu'à la fin du mémoire, fautes d'OCR corrigées à la main AVANT la mesure.
4. **MANIFEST-v2.sha256** (PREREG-v2, KEY-v2, REF-V2, RELEVE-V2, tools/mesure_v2.py) horodaté freetsa (RFC 3161 ; seul le hash part).
5. **UNE mesure** : `python3 -I tools/mesure_v2.py KEY-v2.json transcription/RELEVE-V2.txt REF-V2.txt --mesure`. mesure_v2.py = mesure.py v1 à l'identique, sauf la sélection des lignes (p. 1 L31+ et p. 2) et la graine (2568).

## Métrique et critère (inchangés depuis v1)
- Décodage par la première valeur ; signe absent → « # » ; normalisation : minuscules, sans accents ni ponctuation ni espaces, u=v, i=j=y, lettres doublées réduites ; alignement semi-global (début fixé, fin libre) ; accord = (n − Levenshtein)/n.
- Témoins : 200 clés par permutation des valeurs (graine 2568).
- **RÉUSSITE si accord ≥ 0,85 ET ≥ meilleur témoin + 0,30.** Descriptif post-hoc non décisif : part de mots exacts.
- Si échec : pas de nouvel essai sur la même portion ; p. 3 reste la seule portion neuve.

## Écarts déclarés d'avance
- Le rédacteur de ce PREREG connaît la clé v1, le clair de L01-L30 et a relu L01-L02 sur la vue -bis (ADDENDUM-BIS-v1.md) ; il n'a ni lu ni décodé la portion de test.
- La référence est l'imprimé de Douais (minute BnF fr. 16103), pas la transcription d'époque jointe à la pièce de Pau : quelques variantes graphiques possibles.
