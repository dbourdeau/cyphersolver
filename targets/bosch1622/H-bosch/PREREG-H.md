# PREREG H — lettre des vues 89-90 (Bosch) avec le chiffre glosé des vues 111-112 (22/12/2026)
Écrit et haché avant le tri des gloses, la clé, toute transcription et tout décodage de 89-90. Gel local, sans horodatage externe.
**Déjà vu par l'opérateur (un modèle, Claude)** : l'image de la vue 111, l'ancien relevé Z de 111-112 (G-gloses) et ses paires. Pas encore vu : le nouveau relevé (contenu), les images 89-90. L'opérateur n'est pas aveugle pour la clé ; la clé et les mesures sont donc faites par script, sans choix à la main.

## Clé
Source : releve-gloses.tsv SEUL (sous-agent Sonnet neuf). Rien d'une autre lettre, d'une autre clé, ni d'une régularité supposée de l'alphabet.
Glose normalisée : minuscules, sans accents, j=i, v=u, ß=ss, articles et prépositions de tête ôtés (de, du, la, le, les, des, d', l'), espaces ôtés. Groupe de lettres : ≥ 3 nombres, tous ≤ 30 (ou « ? »). Le reste = code, noté à part. Groupes raturés gardés si glosés.
Étape 1 : groupes où nombres = lettres ; chaque nombre non douteux vote pour sa lettre. Étape 2 : autres groupes, alignés (distance d'édition) avec la clé de l'étape 1 ; un nombre vote si ses deux voisins (ou le bord) concordent. Valeur = lettre à plus de la moitié des votes ; sinon pas de valeur.
Portion à l'écart : environ un tiers des gloses, choisie par un sous-agent neuf qui ne reçoit que id / vue / ligne. Clé d'essai sur le reste ; mesure UNE fois : lettres justes / positions couvertes, après alignement avec la glose, contre 2000 clés mélangées soumises au même alignement. Réussite : ≥ 0,80, au-dessus de tous les témoins, ≥ 15 positions. Échec = arrêt.
Puis clé finale = même script sur toutes les gloses de 111-112 ; hachée avant l'ouverture de 89-90.

## Transcription de 89-90
Deux sous-agents Sonnet neufs, sans clé, sans se voir, images à pleine définition (1251 px, la plus grande servie) agrandies. Alignement A/B ; ACCORD = même nombre, sans « ? » des deux côtés à la fois. Nombre raturé dans A et B : retiré. Série = nombres consécutifs sans mot clair entre eux.

## Test de langue (décisif), une seule application
Positions en ACCORD, décodées par la clé finale ; nombre hors clé ou désaccord = coupure. Modèle 4-grammes de lettres (lissage de C-lecture/tests.py), alphabet abcdefghiklmnopqrstuwxyz. Allemand : Gutenberg 55171 (Simplicissimus). Latin : moronus-1511 latin_corpus.txt. Témoins : 5000 clés, lettres permutées entre les nombres couverts, graine 20261222. z = (réel − moyenne)/écart type, par langue.
Statistique = max(z allemand, z latin), calculée de même pour chaque témoin. **Réussite : aucun témoin ≥ réel ET z ≥ 4 ET ≥ 60 lettres.** (Le seuil était 5 dans C ; 4 ici parce que la lettre est peut-être plus courte. C'est plus lâche, et c'est dit.) Annexe non décisive : français, italien. Une réussite en annexe seule = ÉCHEC du test, signalée comme piste.
Échec = arrêt, pas de lecteurs, pas de retouche de clé.

## Lecture (si réussite)
Deux lecteurs neufs, modèles différents (sonnet, opus), sans outil ; entrée et règle SÛR / PROBABLE / OUVERT de C-lecture/PREREG-C.md, sans la clause « 15 ». Ils ne reçoivent ni clair, ni cote, ni date, ni langue, ni nom. Codes : SÛR si glosés sur 111-112 sans doute, PROBABLE avec une réserve, OUVERT sinon ; comptés à part.
Fraction lue en positions et en mots ; strict = mots sûrs / (mots + codes), chaque code étant un trou ; puis sûrs + probables. Sous 95 % : « lu en partie ».

## Ensuite seulement
Identité de Bosch et croisement avec les vues 73-75. Rien de ces vues n'entre dans la clé, la transcription ou les lecteurs.
Si la mesure échoue : autre chiffre = autre cible.
