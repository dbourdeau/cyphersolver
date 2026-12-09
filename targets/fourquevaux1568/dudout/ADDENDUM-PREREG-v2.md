# ADDENDUM au PREREG-fourquevaux-v2 — écarts déclarés AVANT la mesure (02/12/2026)
PREREG-fourquevaux-v2.md vérifié inchangé (sha256 5dc9aad7…acfb8 = PREREG-fourquevaux-v2.sha256 ; freetsa 16:41:11 GMT). Lancement décidé par Brice le 02/12 (« oui lance fourquevaux v2 »).
Crédit : Musée national et domaine du château de Pau ; photographies B. Lécussan. 🔴 Images privées.

## Ce qui a été fait, dans l'ordre
1. Relevé aveugle v2 par un sous-agent Opus (brief sans aucune valeur, sans clé, sans clair, sans nos transcriptions ni fiches ; interdiction d'ouvrir les vues du clair d'époque) → transcription/RELEVE-V2.txt + SIGNES-V2.md + RELEVE-V2-NOTES.md, gelés : transcription/SHA256-RELEVE-V2.txt (RELEVE-V2 sha256 6ac32910…99cb), freetsa **17:26:59 GMT**. p. 1 = 39 lignes / 1 853 signes ; p. 2 = 36 lignes / 1 468 signes ; 60 étiquettes.
2. Contrôle de la coupure : P1-L01 et P1-L30 du relevé v2 correspondent signe à signe (aux étiquettes près) aux L01 et L30 du relevé v1 ; la frontière entraînement/test est donc la même que prévue.
3. Clé v2 : KEY-v2.json (50 entrées) construite sur P1-L01..L30 seulement, alignée sur TRAIN-V2.txt (Douais n° LXXIII, de « Il est sans doubte » à « la tranquillité qui y estoit », OCR corrigé à la main) par alignement automatique + vote (tools/align_v2.py, qui ne lit que P1-L01..L30), puis contrôle à l'œil. Gelée : SHA256-KEY-v2.txt, freetsa **17:29:36 GMT**, AVANT toute lecture de P1-L31+ et de P2.
4. Référence : REF-V2.txt = Douais, de « et pour ceste cause se tenoit desarmé » à « …et du bien de ce Royaulme » (fin du mémoire ; la minute s'arrête là), OCR corrigé à la main avant la mesure.

## Écarts au PREREG
- **E1 — fichiers de sortie** : mesure_v2.py écrit RESULTAT-v2.json et DECODE-TEST-v2.txt (et non RESULTAT-v1.json / DECODE-HOLDOUT-v1.txt, qui auraient été écrasés). Aucun autre changement que ceux prévus (sélection `tag >= 'P1-L31'`, graine 2568).
- **E2 — vues** : le PREREG prévoyait p. 1 sur les vues -bis 152406 + 152544. Le sous-agent a lu P1-L01..L28 sur les vues -bis mais **P1-L29..L39 sur la vue du 1er envoi 094628275** (bas de page mieux cadré) ; p. 2 entière sur la vue -bis 152255. Les lignes de test P1-L31..L39 viennent donc d'une vue du 1er envoi.
- **E3 — inventaire fin** : distinctions demandées faites quand elles existaient ; le sous-agent n'a trouvé **ni ʒ pointé constant, ni ‡ à double barre, ni ꞉ (deux points superposés) sûr, ni ligature c + ꝏ** ; il a séparé à la place ꝏ en 6 formes (OO, OOa, OOb, OOs, OOd, Oc), ʒ en 4 (3, Z, Zh, Zo), 7 croix, ∴ / ‥. À l'entraînement, **OOb (ꝏ barré) = a et OOa (attaque montante) = o** — l'inverse de l'hypothèse de l'ADDENDUM-BIS-v1, sans effet sur le protocole.
- **E4 — exposition** : l'orchestrateur connaît la clé v1 et le clair de L01-L30 (déjà déclaré). Il n'a affiché aucune ligne P1-L31+ ni P2 ; seul le compte rendu du sous-agent cite quelques étiquettes douteuses du test (ex. « {Zue?} en P2-L12 », « Zh? Oc? » en P2-L17), sans valeur. Aucun décodage de la portion de test avant la mesure.
- **E5 — signes hors clé** : les signes absents de l'entraînement (U, =, M, Cqb, BZ, Zo, Lu, 4t, sl, l), les ratures « ¤ » et les illisibles « ? » donnent « # », comme en v1.
- Inchangés : métrique, normalisation, alignement semi-global, 200 témoins, critère **≥ 0,85 ET ≥ meilleur témoin + 0,30**, une seule mesure, pas de nouvel essai en cas d'échec.
