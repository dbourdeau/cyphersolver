# Test des règles de signes d'idiaquez1577 sur la paire glosée 1410,65-66 : protocole, 23/12/2026

Écrit avant d'ouvrir les images de 1410,65 et 1410,66, leur transcription de chiffre (val65_cipher.txt) et leur clair (val66_clair.txt). Du clair, seul le format a été vu, lettres masquées. Images déjà en local (perez-1578/sources/pares-3576652) : aucune requête à PARES.

Règles, telles que publiées dans dudout/images_3_6/README.md (commit 5554d72369a), sans changement :
R1 petit 2 au-dessus : signe annulé. R2 : 2 + marque de voyelle = f + voyelle. R3 : point avant 7 = ch + voyelle.
R4a tilde : r écrit (sur 30, 33, 35, 36, valeur de base ; ailleurs r final). R4b trait dessous sur 30, 31, 33, 35, 36 : l au lieu de r. R5 : deux points sur 15 = ll.

1. Chiffre : deux transcriptions neuves par deux sous-agents Opus qui ne voient que les images du chiffre et les conventions de formes (ni clé, ni règles, ni clair, ni l'un l'autre). Hachées avant comparaison. L'ancienne transcription ne sert pas au test.
2. Clair : val66_clair.txt, transcription d'octobre 2026, antérieure aux règles, prise telle quelle.
3. test.py (haché avec ce protocole) aligne les signes sur le clair avec la clé gelée. Le signe à tester est un joker, sa règle n'intervient pas dans l'alignement. Réussite d'une occurrence : la tranche de clair qui lui revient égale la valeur de la règle (u/v, i/j/y, ç/z confondus ; ll et l distingués).
4. Occurrences retenues : celles où les deux transcriptions donnent le même signe avec la même marque. Les comptes de A seule et de B seule sont publiés aussi, sans décider.
5. Validité : distance du décodage gelé au clair <= 0,35 par lettre pour les deux transcriptions, sinon test nul.
6. Une règle PASSE si n >= 3, réussite >= 80 %, et taux supérieur à celui de chacun des 200 tirages de n signes sans marque (graine 1577) comparés à la même valeur attendue. n < 3 : NON TESTABLE. Sinon : ÉCHOUE.
7. Une seule passe. Résultat publié quel qu'il soit. Le titre d'idiaquez1577 reste le compte du protocole initial (467/516, 640/703) ; une règle qui passe change seulement le second compte et son commentaire.
