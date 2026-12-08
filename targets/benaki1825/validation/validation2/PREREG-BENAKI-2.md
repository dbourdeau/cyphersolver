# PREREG-BENAKI-2 — second passage : inventaire refait par analyse d'image (clé v3), re-mesure sur la même portion de test (07/12/2026)

Demandé par Brice (relayé par 🔎 Recherche) : refaire l'alphabet par analyse d'image avancée dans un sous-agent Fable, appliquer ses recommandations sans validation, puis re-mesurer.
Écrit avant le lancement du sous-agent.

## Ce que ce test peut et ne peut pas prouver (déclaré d'avance)
La portion de test (1/26 recto L15–L26 + verso) n'est PLUS neuve pour moi : j'ai vu son décodage v2, la lecture indépendante, et les 20 réponses de Brice à la planche.
Le sous-agent d'inventaire, lui, ne la voit pas : il ne reçoit que les pièces d'entraînement (1/27, 1/28, 1/29, 1/31, 1/26 L01–L11) et, pour les formes seulement, le complément (1/16, 1/17, 1/22, 1/25).
Fuite déclarée : le seul renseignement tiré du test que je lui donne est « l'inventaire v2 est incomplet, des formes de cette main n'y figurent pas » ; aucune forme précise, aucune ligne, aucune réponse de Brice.
Conséquence : un score ≥ 0,80 vaudra « clé validée en partie, sur portion déjà vue par l'opérateur mais pas par ceux qui ont fait la clé, la transcription et la lecture ». La validation pleine demandera une pièce jamais décodée.

## Procédure
1. Sous-agent Fable : inventaire v3 (formes) + clé v3 à partir de l'entraînement seul. Il n'ouvre ni `aveugle/`, ni `validation/`, ni `lecteur/`, ni `lecture/`, ni `apres-planche/`, ni 1/26 au-delà de L11.
2. Gel de INVENTAIRE-V3.md, CLE-V3.tsv et du décodeur (sha256 + RFC 3161).
3. Nouvelle transcription aveugle de la portion de test par un agent neuf qui ne reçoit que l'inventaire v3 (formes, sans valeurs) et les images de test. Gel.
4. Décodage mécanique (même règle que dec_v2.py, clé v3). Aucune retouche.
5. Lecture par un lecteur neuf (agent Opus : chaîne décodée seule, règle d'orthographe phonétique, sujet général), mêmes consignes que la première fois. Gel.
6. Score par validation/score_benaki.py (inchangé, sha noté au gel). Une seule exécution.

## Barres (inchangées)
score = signes des mots LUS / signes décodables. ≥ 0,95 : lecture au sens des 95 % ; 0,80–0,95 : clé validée comme clé (ici « en partie », voir plus haut) ; < 0,80 : non validée.
Référence : premier test 0,5929 (201 signes lus sur 339 ; 83 douteux, 55 non lus). Portion < 300 signes décodables : résultat indicatif seulement.
