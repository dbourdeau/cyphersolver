# Avenant 2 au PREREG — 21/12/2026, agent Opus 5.5 (fil 🔓) — écrit et haché AVANT la mesure unique sur H
Fait avant cet avenant (sur T seul, H jamais décodée, ni statistique ni inventaire de signes de H) :
- Clé construite à partir des paires de c. 64r (clair d'époque) et des gloses de c. 54r (cle64r/PAIRES-64r-54r.md), puis complétée et corrigée
  par lecture du sens sur T seul (cle64r/KEY.tsv : source de chaque entrée ; 33 entrées).
- Réductions de transcription choisies sur T et appliquées telles quelles à toutes les lignes (T et H) :
  R3 : « oo » -> un signe Z (le « t » de Fabritio, benefitii ; lecture de forme douteuse à ~10 px) ;
  R4 : « q3 » -> un signe R (q à queue en crochet, cf. ꝗ de c. 64r ; valeur « ri » tirée de « uostri », faible).
- Gate (PREREG §2) : S_T = 0,5577 >= 0,55 (scripts/measure2.py gate). Lecture suivie partielle L16-L21 (« Fabritio … stanno di male uoglia »,
  « ha male animo », « pareua alli amici uostri », « tener pratiche … Napoli … e ne dubita », « landare a Liuorno … Liuorno e perso »).
  Écart : la lisibilité est partielle (beaucoup de mots non lus) ; le gate chiffré est passé de peu (0,5577).
Mesure : INCHANGÉE (lexique c24b3739, coverage MINL 4, 200 témoins par permutation des valeurs de la clé, graine 19122026).
Succès si S_H >= 0,55 ET S_H >= max(témoins) + 0,20. Une seule exécution : `python3 -I scripts/measure2.py measure`. H grillée ensuite.
Écarts dits d'avance : clé ajustée sur T par le sens (risque de surajustement : c'est ce que mesure H) ; R3/R4 sont des choix de lecture ;
gel local seulement (convention #1014 non remplie : rien ne doit être poussé selon le brief).
