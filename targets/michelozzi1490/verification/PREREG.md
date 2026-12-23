# Protocole — michelozzi1490 (gelé le 22/12/2026, avant toute nouvelle transcription)
Clé `key.tsv` tirée des seules gloses d'époque de GC 29.132 cc. 25r, 31r, 39r (Lorenzo de' Medici à N. Michelozzi, Rome, déc. 1489-févr. 1490). Elle n'est plus modifiée avant la mesure.
Hypothèse : cette clé est celle des lettres non lues d'Antonio da Colle au même Michelozzi (GC 29.91.d cc. 40r, 41r, 44r ; cat. 11298, 11348, 11349) et de GC 29.137 c. 16r (cat. 11294).
Contamination déclarée : j'ai vu les anciennes transcriptions (issue #2801) ; « e r q π ÷ 6 » m'a paru être « baroni » (2 c q π ÷ 6). Ce groupe est exclu de la mesure.
Lecteurs : deux sous-agents Opus indépendants, sans la clé, sans les anciennes transcriptions, à partir des recadrages. Codes de signes = colonne 1 de key.tsv, décrits par leur forme, sans valeur. SHA-256 de chaque transcription avant décodage.
Mesure principale (une fois), lecteur A, jetons de cc. 40r + 41r + 44r :
 - couverture = part des jetons présents dans la clé, seuil 0,80 ;
 - score trigramme par lettre (italien, corpus local, clair d'époque en priorité) du texte décodé, suites séparées ;
 - 2 000 témoins : valeurs de la clé permutées au hasard entre signes (graine 22121490) ;
 - réussite si score > tous les témoins ET z >= 4 ET couverture >= 0,80. Même calcul pour B, à titre de contrôle, et pour c. 16r à part (50 jetons, informatif).
Deuxième mesure, portion glosée tenue à l'écart : c. 41r de GC 29.132 (non ouverte à ce jour), transcrite par un lecteur ; gloses lues ensuite par moi ; accord lettre à lettre rapporté, sans seuil.
Compte de lecture : un mot est « sûr » si tous ses signes ont une valeur de la clé gelée, si A et B concordent et si c'est un mot italien ou un nom attendu ; sinon « probable » (= trou). Pas de « lu » sans cela.
Échec = « decoded, not read », dit en tête.
