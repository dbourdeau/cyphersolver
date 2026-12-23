# Protocole : BayHStA, Gesandtschaft Wien 129, lettres et minutes de janvier 1718
Ecrit le 23/12/2026 17:26 CET, avant toute transcription. Aucun score connu.

Deja vu par le coordinateur : les 22 vues reduites a environ 1000 pixels (mise en page ; quelques gloses et nombres frequents se lisent, y compris sur les pages tenues a l'ecart), et deux morceaux a taille d'origine (030R, 010R). Rien n'a ete copie. Les pages tenues a l'ecart ne seront plus ouvertes par le coordinateur avant le hachage de la cle.

## Pieces
Quatre lettres glosees de Munich, janvier 1718 (vues 011 droite-013, 017-018 gauche, 029-033, 047 droite-050) ; deux minutes sans clair apparent (008-011 gauche ; 040-044). La vue 018 droite, autre minute, est laissee.

## Copies (agents aveugles, chacun son dossier d'images)
- Apprentissage : 011R 012L 012R 013L 047R 048L 048R 049L 049R 050L 050R 029L a 033R. Copies T1 et T2.
- Tenue a l'ecart : 013R (post-scriptum sur feuillet separe), 017L, 017R, 018L (lettre du 21 janvier). Copies H1 et H2.
- Minutes : copies M1 et M2.
- Clair seul : pour toutes les pages glosees, une copie K du texte et des gloses, sur des images ou les nombres sont masques, par des agents qui ne voient jamais les nombres. K ne sert ni a la cle testee ni a la mesure : elle controle T et H apres coup, et le nombre de desaccords est donne.

## Cle et mesure
- Cle testee : cle_gloses.py sur T1 et T2 (meme nombre et meme glose dans les deux copies ; grade A : deux places au moins et deux tiers des places ; sinon B). Aucune retouche a la main.
- Hachage de la cle, de T1, T2, H1, H2, puis une seule execution de mesure_places.py gloses, 60 places exigees, 0.80, et 0.30 au-dessus du meilleur temoin pour chacune des cinq graines (1000 cles aux valeurs redistribuees par graine). Sinon : echec, dit en tete, cle proposee et non validee.
- Ensuite seulement : cle finale tiree de T, H et K (sans score propre).

## Minutes
- Controle de langue : temoin_minutes.py, cle testee (A et B), nombres lus pareil dans M1 et M2, modele de trois lettres appris sur le clair de T1. Reussite : au-dessus de chacun des 5000 temoins.
- Lecture. Mot sur : tous ses groupes ont une valeur de la cle finale vue a l'identique dans les deux copies des gloses, le nombre est le meme dans M1 et M2 (ou tranche sur l'image, dit), et le mot est francais et tient dans la phrase. Mot probable : une valeur deduite du contexte ou vue dans une seule copie. Le reste est un trou. Seuls les mots chiffres comptent ; les nombres de 700 et plus sans glose (noms propres de code) sont comptes a part et jamais devines.
- Un second lecteur aveugle recoit les nombres et la cle, pas la lecture ; les deux lectures sont comparees et les desaccords donnes.
- Pas de "lu" sous 95 pour cent de mots surs.

## Limites
Tous les copistes sont des agents Claude ; deux copies aveugles ne sont pas tout a fait independantes. Empreintes locales seulement. Aucune personne n'a verifie les copies.
