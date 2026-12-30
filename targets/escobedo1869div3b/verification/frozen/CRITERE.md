# Critère, écrit avant tout décodage des pages nouvelles et avant toute comparaison des deux copies (30/12/2026)

**Objet.** La clé publiée de 25 lettres (targets/escobedo1869div3/key.tsv, PR #4714), tirée d'autres lettres, donne-t-elle de l'espagnol sur les pages nouvelles ? La clé est prise telle quelle : aucune valeur ajoutée ni changée. Toutes les pages nouvelles sont donc tenues à l'écart de la clé.

**Texte mesuré.** Consensus mécanique des copies A et B gelées (GEL-COPIES.sha256) : nombre gardé s'il est le même dans les deux copies après alignement ; sinon « # », lettre non couverte. Aucun arbitrage avant la mesure. v3_p328 et v3_p327 (secondes photographies de v3_p325 et v3_p326) sont comptées pour l'accord de copie mais pas pour la mesure ni pour le total.

**Lettres cohérentes.** Dans chaque passage chiffré (entre deux mots en clair), part des lettres décodées couvertes par le meilleur découpage en mots du lexique espagnol du dépôt (lang/lexicons/es.json.gz, mots de 4 lettres au moins, fréquence 3 au moins, ñ = n) et de la liste fermée COURTS de scripts/lib.py (y compris les mots d'une lettre a, y, o, e, u). Dénominateur : tous les nombres du texte mesuré, « # » compris.

**Témoins.** 200 clés obtenues en permutant les 25 lettres de la clé (graine 20261230), mêmes textes, même mesure.

**Seuil.** Passe si part ≥ 0,85 ET part ≥ meilleur témoin + 0,30. Verdict pour l'ensemble, puis page par page. Une seule mesure ; aucun seuil, lexique ou script modifié après. Une page qui ne passe pas est signalée comme telle même si elle se lit.

**Calage** (scripts/calage.py), fait uniquement sur les sept lettres déjà publiées : 0,925 contre 0,478 au mieux pour 200 permutations. Dix-huit réglages essayés ; celui-ci a la couverture la plus haute. La liste COURTS a été écrite par un agent qui connaissait les lettres publiées.

**Limites connues d'avance.** Les mots courts gonflent les témoins ; noms propres et graphies anciennes absents du lexique baissent la part ; les pages de moins de 60 nombres sont peu probantes. Les deux copistes sont deux agents du même modèle.
