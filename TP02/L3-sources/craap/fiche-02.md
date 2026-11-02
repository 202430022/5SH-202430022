# Fiche CRAAP — Source 2 (PortSwigger Research)

```
FICHE D'ÉVALUATION CRAAP
─────────────────────────────────────────────
Source : Scalable Vector Grief
URL : https://portswigger.net/research/scalable-vector-grief
Éditeur / auteur : PortSwigger — Gareth Heyes (Researcher)
Type de source : Engineering blog / recherche technique
Axe de veille : Axe 1 — Cybersécurité applicative
Type de veille : Sectorielle
Date de consultation : 27 octobre 2026

CURRENCY (actualité)                     5 / 5
  Date de publication : 27 octobre 2026
  Dernière mise à jour : 27 octobre 2026
  L'information est-elle encore valide ? Oui, recherche récente et très technique sur les SVG sanitizers.

RELEVANCE (pertinence)                   4 / 5
  Répond à quelle question de veille ? Question 1 de l'Axe 1 : quelles catégories de vulnérabilités touchent le plus les applications web, et comment la surface d'attaque évolue (ici, XSS via SVG).
  Niveau technique adapté ? Élevé — article de recherche avec PoC et code. Pertinent pour une équipe technique qui doit évaluer ses outils de sanitisation.

AUTHORITY (autorité)                     4 / 5
  Qui écrit ? Gareth Heyes, chercheur chez PortSwigger, auteur identifiable avec un historique de recherches publiées (Burp Suite, XSS).
  Qui publie ? PortSwigger, entreprise reconnue en sécurité applicative (créateur de Burp Suite). Crédibilité technique établie.

ACCURACY (exactitude)                    4 / 5
  Les affirmations sont-elles sourcées ? Oui — PoC concrets, repos GitHub des sanitizers testés (svg-sanitizer, svg-hush, DOMPurify, etc.), méthodologie décrite (8 bibliothèques testées, 6 contournées).
  Vérifiable ailleurs ? Oui — les repos sont publics, les PoC sont reproductibles. D'autres chercheurs peuvent confirmer.

PURPOSE (intention)                      3 / 5
  Informer, vendre, convaincre, recruter ? Informer et démontrer l'expertise — PortSwigger vend Burp Suite et promeut son écosystème de recherche. L'article reste technique et non promotionnel directement, mais le but commercial (crédibilité de la marque) est présent.
  Biais détectables ? Léger biais de marque : la recherche met en valeur l'expertise de PortSwigger. Pas de promotion directe d'un produit dans l'article.

TOTAL                                    20 / 25

DÉCISION :  ☑ Retenue   ☐ Retenue avec réserve   ☐ Rejetée
JUSTIFICATION (3 à 5 lignes) :
Recherche technique récente et rigoureuse sur les contournements de sanitizers SVG (XSS), avec PoC
reproductibles et repos publics. Très pertinent pour l'Axe 1 (sécurité applicative) : montre que les
bibliothèques de sanitisation ne suffisent pas et qu'il faut combiner plusieurs couches de défense.
Source retenue telle quelle, mais à recouper avec les advisories des bibliothèques concernées avant
toute décision de migration. Le critère Purpose n'est pas maximal en raison de l'intérêt commercial
de PortSwigger (promotion de son expertise et de son écosystème).
```