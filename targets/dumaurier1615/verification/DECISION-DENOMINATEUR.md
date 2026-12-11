# Décision (09/12/2026, avant toute CV v2 et tout gel) : jetons non glosés exclus du dénominateur
Écrite et codée dans tools/mesure_v2.py (sha256 fa666903…, gelé aussi dans mesure-B/mesure_v2-GELE.py et cité par PREREG-B horodaté
2026-12-09 10:09:42 GMT) AVANT le calcul de la CV v2 : un jeton n'est compté que s'il est sous un mot de glose rattaché à sa rangée
(x à ±35 px d'un mot, ou entre deux mots séparés de ≤ 160 px ; rattachement dy ∈ [−10, 80] px, même page/côté). Les jetons sans glose
au-dessus sont exclus du décodé et donc du dénominateur LCS/décodé ; la même couverture s'applique aux 200 témoins.
