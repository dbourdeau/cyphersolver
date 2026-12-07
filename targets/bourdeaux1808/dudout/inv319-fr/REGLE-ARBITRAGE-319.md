# Règle d'arbitrage — inv. 319 (1808), figée AVANT les passes, 05/12/2026
1. Deux passes aveugles indépendantes A et B (sous-agents Opus), mêmes bandes HD (bandes/), consigne
   CONSIGNE-PASSE-319.md, sans clair, sans table, sans la transcription 1000 px du passage API du 05/12.
2. Comparaison ligne à ligne (difflib) sur les jetons `nombre+marque` ; `--`, `(`, `)` et les corrections `[n]` ne
   comptent pas comme groupes (les `--` sont gardés à part, information de mise en page).
3. Groupe identique en A et B → retenu (le `?` n'est gardé que si A ET B doutent).
   Désaccord (chiffre, marque, omission, ajout) → arbitre C (3ᵉ sous-agent Opus, aveugle au clair), sur un
   recadrage agrandi de la ligne : il choisit A, B ou une 3ᵉ lecture ; s'il hésite → lecture suivie de `?`.
   Un groupe `?` reste dans le texte mais compte comme non sûr (confiance au plus MED dans la table).
4. Interdit : corriger une transcription d'après le clair, une table ou un alignement. Toute correction ultérieure =
   nouvelle version gelée, l'ancienne gardée, écart déclaré.
5. Gel (sha256) des transcriptions fusionnées dans GELS-319.sha256 AVANT tout alignement.
