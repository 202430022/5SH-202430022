# Plan de veille - Endlassy

**Cours :** 420-5SH-AA - Veille et intégration technologique
**Étudiant :** Alix VIGNY
**Date :** 26 octobre 2026

---

## Vue d'ensemble

| Axe | Portée | Types de veille mobilisés |
|---|---|---|
| A1 - Cybersécurité applicative | Large | Sectorielle, sécurité, stratégique |
| A2 - Sécurité de la chaîne d'approvisionnement logicielle | Moyenne | Sectorielle, réseaux sociaux, réglementaire |
| A3 - Outils de scan et de détection (Trivy, Snyk, Semgrep) | Ciblée | Sectorielle, réseaux sociaux, stratégique |

> Les trois axes ne se recoupent pas, mais A1 et A2 se nourrissent l'un l'autre : le premier donne le contexte général, le second creuse un problème précis à l'intérieur. A3 est à part, ce qui garantit que si un axe s'épuise, le carnet ne meurt pas. Quatre types de veille sont couverts, dont les trois obligatoires (sectorielle, stratégique, réseaux sociaux) plus la sécurité/vulnérabilités.

---

## Axe 1 - Cybersécurité applicative

**Objectif**
Déterminer quelles pratiques de sécurité applicative une petite équipe de développement devrait adopter en priorité, compte tenu de ses ressources limitées (équipe TI de 4 personnes).

**Questions de veille**

1. Quelles catégories de vulnérabilités touchent le plus souvent les applications web en 2026, et comment cette répartition évolue-t-elle ?
2. Quels outils d'analyse (SAST, SCA, scan de conteneurs) sont accessibles à une équipe sans budget de sécurité dédié ?
3. Quelles pratiques les organisations comparables intègrent-elles réellement à leur pipeline, par opposition à ce qui est recommandé sur papier ?

**Mots-clés**
sécurité applicative, application security, AppSec, OWASP, SAST, SCA, vulnérabilité web, sécurité CI/CD, CVE, zero-day

**Requêtes booléennes**

1. `("application security" OR AppSec) AND (SAST OR SCA OR "pipeline") -certification -formation`
2. `("SSRF" OR "server-side request forgery") AND (OWASP OR CVE) -recrutement`
3. `("zero-day" OR CVE) AND ("web application" OR "web app") -job -hiring`

> L'exclusion de `certification` et `formation` élimine le bruit publicitaire des organismes de formation. La requête 2 cible une classe de faille précise (SSRF) pour éviter la noyade dans les annonces génériques.

**Types de veille**
Sectorielle (état des pratiques) · Sécurité (vulnérabilités concrètes) · Stratégique (rapports annuels)

**Sources ciblées**

| Source | Type de source | Fréquence |
|---|---|---|
| OWASP - Top 10 et Cheat Sheets | Documentation officielle | Mensuel |
| GitHub Security Advisories (écosystème web) | Source primaire (avis) | Quotidien |
| NVD - National Vulnerability Database | Source primaire (CVE) | Quotidien |
| PortSwigger Research | Engineering blog | Hebdomadaire |
| The Hacker News | Média spécialisé | Quotidien |
| r/netsec | Communauté | Hebdomadaire |
| Rapport annuel Verizon DBIR | Rapport sectoriel | Annuel (dossier `Stratégique`) |

---

## Axe 2 - Sécurité de la chaîne d'approvisionnement logicielle

**Objectif**
Décider si l'équipe devrait mettre en place un inventaire de dépendances (SBOM) et un contrôle automatisé des paquets tiers, et à quel coût d'effort.

**Questions de veille**

1. Quels incidents récents ont impliqué des dépendances compromises, et par quel vecteur ?
2. Le SBOM devient-il une exigence contractuelle ou réglementaire dans les marchés qui nous concernent ?
3. Quels outils gratuits permettent de détecter une dépendance compromise avant sa mise en production ?

**Mots-clés**
supply chain attack, SBOM, dépendances compromises, typosquatting, npm malicious package, provenance, GitHub Actions security

**Requêtes booléennes**

1. `("supply chain attack" OR "malicious package" OR SBOM) AND (npm OR PyPI OR "open source") -webinar`
2. `"supply chain attack" AND (npm OR PyPI OR "GitHub Actions") -recrutement`
3. `"SBOM" OR "software bill of materials" AND (adoption OR standard) filetype:pdf`

> La question 2 est de la veille **réglementaire**, la 1 est de la veille **sectorielle**, la 3 est de la veille **technique**. Un seul axe couvre trois angles, ce qui est plus efficace que d'ouvrir trois axes distincts.

**Types de veille**
Sectorielle · Réseaux sociaux et communautés · Réglementaire

**Sources ciblées**

| Source | Type de source | Fréquence |
|---|---|---|
| GitHub Security Advisories - flux | Source primaire (avis) | Quotidien |
| GitHub Blog - Security | Engineering blog | Hebdomadaire |
| Snyk Blog | Média spécialisé / éditeur intéressé (à surveiller) | Hebdomadaire |
| CISA - directives SBOM et advisories | Organisme public / réglementaire | Mensuel |
| r/cybersecurity | Communauté | Hebdomadaire |
| Krebs on Security | Média spécialisé | Hebdomadaire |
| Rapport Snyk « State of Open Source Security » | Rapport sectoriel | Annuel (dossier `Stratégique`) |

> Chuck note explicitement que Snyk vend un produit dans ce domaine. On garde la source, parce qu'elle publie de la recherche de qualité, mais l'annotation prépare déjà la fiche CRAAP : le critère *Purpose* ne sera pas 5/5.

---

## Axe 3 - Outils de scan et de détection

**Objectif**
Établir quel outil de scan (Trivy, Snyk, Semgrep, Dependabot) est le plus adapté à une PME avec équipe TI de 4 personnes, pour le recommander à l'expérimentation (L5).

**Questions de veille**

1. Quelles sont les nouveautés et les limites de Trivy, Snyk, Semgrep et Dependabot (couverture, faux positifs, coût) ?
2. Comment ces outils se comparent-ils sur des dépôts réels (benchmarks, retours praticiens) ?
3. Lequel est le plus adapté à une petite équipe (coût, prise en main, intégration CI) ?

**Mots-clés**
Trivy, Snyk, Semgrep, Dependabot, vulnerability scanner, SAST, SCA, false positive, benchmark

**Requêtes booléennes**

1. `(Trivy OR Snyk OR Semgrep) AND (comparison OR benchmark OR "false positive")`
2. `site:github.com Trivy releases`
3. `intitle:review (Trivy OR Snyk OR Semgrep)`

**Types de veille**
Sectorielle · Réseaux sociaux et communautés · Stratégique

**Sources ciblées**

| Source | Type de source | Fréquence |
|---|---|---|
| Releases GitHub - aquasecurity/trivy | Source primaire (releases) | Hebdomadaire |
| Releases GitHub - semgrep/semgrep | Source primaire (releases) | Hebdomadaire |
| Hacker News | Communauté | Quotidien |
| Chaîne YouTube technique | Vidéo technique | Hebdomadaire |
| ThoughtWorks Technology Radar | Rapport stratégique | Trimestriel (dossier `Stratégique`) |
| Stack Overflow Developer Survey | Rapport sectoriel | Annuel (dossier `Stratégique`) |

---

## Routine de veille

| Fréquence | Durée | Quand exactement | Quoi |
|---|---|---|---|
| Quotidien | 10 min | Lundi au vendredi, 8 h 15, avant le premier cours | Parcourir Inoreader, étiqueter, marquer le reste comme lu |
| Hebdomadaire | 30 min | Mardi, 12 h 15 | Lire les articles étiquetés, rédiger l'entrée de la semaine |
| Mensuel | 45 min | Premier lundi du mois, 13 h | Dossier `Stratégique`, révision des sources, désabonnements |

> Des jours et des heures réels, un total d'environ 1 h 25 par semaine. C'est tenable sur dix semaines. Un plan annonçant deux heures par jour serait refusé, non pas parce que c'est trop ambitieux, mais parce que c'est faux.

---

## Schéma du système

```
   SOURCES PUSH                    SOURCES PULL
   ─────────────                   ─────────────
   Flux RSS (blogues, docs)        GitHub Trending
   Alertes Google (3)              Hacker News
   Releases GitHub                 Offres d'emploi (mensuel)
   Infolettre                      Rapports annuels (DBIR, ENISA…)
   Reddit, YouTube
           │                              │
           └──────────────┬───────────────┘
                          ▼
                  ┌───────────────┐
                  │   INOREADER   │   4 dossiers, 4 étiquettes
                  └───────────────┘
                          │
                  étiquetage quotidien
                          ▼
                  ┌───────────────┐
                  │    CARNET     │   1 entrée / semaine
                  └───────────────┘
                          │
                          ▼
              ACTION : surveiller · tester ·
              partager · écarter · recommander
```

---

## Indicateurs

| Indicateur | Cible | Ce qu'il révèle si la cible n'est pas atteinte |
|---|---|---|
| Articles étiquetés / articles parcourus | Entre 5 % et 15 % | Sous 5 % : mes sources sont mal choisies. Au-dessus de 15 % : je ne trie pas assez sévèrement. |
| Entrées de carnet | 1 par semaine, sans exception | Ma routine ne tient pas ; il faut déplacer le créneau, pas m'en vouloir. |
| Sources ayant produit au moins une entrée | Au moins 8 sur 20 d'ici la semaine 10 | Les autres sont du bruit et devraient être coupées. |
| Signaux faibles repérés | Au moins 2 sur l'ensemble | Je ne lis que des sources grand public qui reprennent les mêmes nouvelles. |

> Chaque indicateur est associé à une **action corrective**, pas seulement à un chiffre. C'est ce qui alimentera la section 3 du bilan final : l'évolution du système.

---

## Ce qui ferait échouer ce plan

| Ce qui serait écrit | Le problème |
|---|---|
| « Objectif : me tenir informé des nouveautés en cybersécurité » | Aucune décision en vue, aucune limite au sujet |
| « Mots-clés : sécurité, tech, dev » | Produira des milliers d'articles par jour, dont presque rien d'utile |
| « Sources : Google, YouTube, Reddit » | Ce sont des plateformes, pas des sources. Il faut nommer les chaînes, les subreddits, les auteurs. |
| « Routine : je vais consulter mes flux régulièrement » | Aucun jour, aucune heure - le carnet sera vide en semaine 7 |
| Trois axes : Docker, Kubernetes, conteneurisation | C'est un seul axe présenté trois fois |
| « Fréquence : quotidien » pour un rapport annuel | Signale que la colonne a été remplie sans réfléchir |

---

## Usage de l'IA générative

Assistant IA utilisé pour structurer le plan et réviser le français. Les sources, les questions de veille et les choix d'axes sont les miens. Les résumés de carnet, évaluations CRAAP et bilan seront rédigés par moi.