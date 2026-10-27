# L2 - Justification de la configuration Inoreader

## Dossiers (4)

- **Axe 1 - Cybersécurité applicative** : regroupe OWASP, NVD, GitHub Advisories web, PortSwigger, The Hacker News, r/netsec. Dossier le plus volumineux ; alimente les entrées sur les failles et correctifs.
- **Axe 2 - Chaîne d'approvisionnement** : GitHub Blog Security, Snyk Blog, CISA, r/cybersecurity, Krebs. Faible volume, fort signal (attaques ciblées).
- **Axe 3 - Outils de scan** : releases Trivy/Semgrep, Hacker News, YouTube, Technology Radar. Orienté comparaison et nouveautés.
- **Stratégique** : volontairement à faible volume. Contient CISA KEV (flux RSS) et CNCF blog, plus les rapports annuels consultés manuellement (Verizon DBIR, ENISA Threat Landscape, Mandiant M-Trends, CrowdStrike, ThoughtWorks Radar, Stack Overflow Survey, GitHub Octoverse, Snyk State of OSS Security). Consultation 1x/mois le vendredi - évite de noyer les flux quotidiens avec des rapports lourds.

La séparation par axe permet de répondre directement aux questions de veille de chaque axe et de produire des entrées de carnet ciblées.

## Étiquettes (4)

| Tag | Logique |
|---|---|
| `à-tester` | Outil ou pratique à expérimenter sur nos dépôts (alimente la recommandation L5) |
| `signal-faible` | Émergence à surveiller, pas encore établie (minimum 2 au total dans le carnet) |
| `à-partager` | Pertinent pour l'équipe TI ou le gestionnaire |
| `sécurité` | Faille, CVE, avis de sécurité (priorisation des mises à jour) |

## Traitement hebdomadaire du flux

- **Quotidien (10 min, 8 h 15)** : scan Inoreader, triage par tag, marquage `à-lire` si > 2 min de lecture.
- **Hebdomadaire (30 min, mardi 12 h 15)** : lecture approfondie des articles étiquetés, rédaction d'une entrée de carnet si signal retenu.
- **Mensuel (45 min, 1er lundi, 13 h)** : dossier `Stratégique`, révision des sources, désabonnements documentés (nourrit le L5).

Règle des 2 minutes et scan en trois niveaux. Un flux non lu n'est pas de la veille.

## Flux configurés (≥ 20)

Abonnements RSS actifs (~22) répartis sur les 3 axes + Stratégique : OWASP, GitHub Advisories, NVD, PortSwigger, The Hacker News, r/netsec, GitHub Blog Security, Snyk Blog, CISA advisories, r/cybersecurity, Krebs, Trivy releases, Semgrep releases, Hacker News, YouTube technique, ThoughtWorks Radar, CNCF blog, CISA KEV. **Alertes Google (3)** : `"supply chain attack" AND (npm OR PyPI)`, `CVE AND (Node.js OR PHP)`, `Trivy OR Semgrep release`. **Flux communautés (3)** : r/netsec, r/cybersecurity, Hacker News. **Releases GitHub (2)** : aquasecurity/trivy, semgrep/semgrep. **Infolettre (1)** : Snyk newsletter (courriel → flux Inoreader).

## Captures d'écran (`captures/`)

1. `01-dossiers.png` - arborescence des 4 dossiers.
2. `02-flux.png` - page d'un flux (ex. NVD).
3. `03-tags.png` - gestion des étiquettes.
4. `04-sauvegardes.png` - articles sauvegardés/tagués.
5. `05-alertes.png` (optionnel) - alertes Google en flux.
6. `06-releases.png` (optionnel) - flux releases GitHub.

L'export OPML est déposé sous `export.opml` (`Préférences → Importer/Exporter → Exporter en OPML`).