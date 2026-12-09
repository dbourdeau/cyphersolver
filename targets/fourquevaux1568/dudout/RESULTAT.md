# RÉSULTAT v1 — mesure unique (02/12/2026)
Protocole : PREREG-fourquevaux-v1.md ; MANIFEST-v1.sha256 (sha256 1c6dfe5f…f64a67f) horodaté par freetsa (RFC 3161) le **2 déc. 2026, 11:56:44 GMT** (MANIFEST-v1.tsq/.tsr ; seul le hash est parti) ; mesure lancée après vérification du manifeste.

| Grandeur | Valeur |
|---|---|
| Signes de test (L15-L30) | 754 |
| Lettres décodées / lettres de référence alignées | 783 / 785 |
| **Accord en caractères** | **0,800** |
| Meilleur témoin (200 clés permutées, graine 1568) | 0,281 (moyenne 0,176) |
| Critère ≥ 0,85 ET ≥ témoin max + 0,30 (= 0,581) | **ÉCHEC** (marge vérifiée, seuil absolu manqué de 0,05) |

→ Clé v1 **non validée** au sens du protocole. Portion L15-L30 **grillée** (ne plus jamais servir de test).

## Diagnostic (post-hoc, non décisif)
- 58 % des mots de la référence sont rendus exactement, 36 % à moitié ou plus, 6 % manqués (tools/mots_posthoc.py) ; le décodage brut (DECODE-HOLDOUT-v1.txt) se lit pourtant presque entièrement par le sens à côté du clair.
- Cause principale : le relevé aveugle a regroupé sous une seule étiquette **W (ꝏ)** au moins deux signes, l'un pour *a*, l'autre pour *o* (« fandz », « san intentian »). Même phénomène plus rare pour **3**, **+**, **C**, **:** (∴ = s / ꞉ = « par » ?) et **E** (« qui » / « on »).
- Les « mots en clair » {querquam} {som} (L23) et {som con} (L09) relevés par le sous-agent sont en fait du chiffre (« communicquer », etc.).
## Suite proposée (v2, non faite)
Relevé aveugle v2 séparant les formes de ꝏ, ʒ, †, ɛ, ∴/꞉ ; clé v2 sur page 1 L01-L30 ; test pré-enregistré sur une portion neuve (page 1 L31-L39 + page 2, ≥ 300 lettres), nouvel horodatage.
