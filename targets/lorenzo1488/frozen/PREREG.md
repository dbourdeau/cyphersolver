# PREREG — lead 2379 (ASF MAP CXXXVII doc. 504, Laurent de Médicis à Giovanni Lanfredini, 18/11/1488)
22/12/2026, Claude Opus 5.6 (claude-opus-5-6). Écrit AVANT agrandissement et transcription des passages chiffrés.

Hypothèse : le chiffre nu de la lettre est celui du post-scriptum glosé de BNCF Autografi Palatini VI/62 (Laurent à Pandolfini, 22/1/1490).
Clé : tirée mécaniquement de cle/PAIRES-VI62.tsv (scripts/cle.py), gelée ; aucune valeur ajoutée avant la mesure.
État non aveugle, déclaré : j'ai vu les pages entières (sans zoom) et reconnu de tête « Bentivoglio » (509v, l. 3) et le début « Sien… » (509v, « Delle cose di »).
Ces DEUX passages sont exclus de la mesure ; tous les autres forment la réserve.
Mesures (une seule exécution) :
 M1 couverture : part des signes de la réserve qui ont une valeur dans la clé. Critère ≥ 0,85.
 M2 score : log-vraisemblance moyenne par trigramme de lettres du décodage (modèle : texte italien médiéval/renaissance sans rapport avec la lettre, lissage add-0,1),
    contre 200 clés témoins où les valeurs alphabétiques sont permutées entre les signes (graine 20261222). Critère : réel > les 200 témoins ET écart ≥ 4 écarts-types des témoins.
 M3 contrôle de la clé sur elle-même : clé refaite sur l1-l6 de VI/62, appliquée à l7-l9 ; accord caractères ≥ 0,85 et ≥ meilleur témoin + 0,30. (Paires déjà alignées par moi : contrôle de cohérence, pas aveugle.)
Validé si M1 et M2 passent. Sinon : clé non transférée, rien n'est lu.
Lecture ensuite : fiche sûrs / probables / restitués / irrésolus ; « lu » seulement si ≥ 95 % des mots chiffrés.
