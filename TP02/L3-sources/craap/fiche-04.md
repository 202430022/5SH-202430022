# Fiche CRAAP — Source 4 (communauté Reddit)

```
FICHE D'ÉVALUATION CRAAP
─────────────────────────────────────────────
Source : Google paid me $90,000 for this RCE (post r/netsec)
URL : https://www.reddit.com/r/netsec/comments/1x3v6od/google_paid_me_90000_for_this_rce/
Éditeur / auteur : u/TradeGold6317 (posteur) — Simon Koeck (auteur du writeup lié)
Type de source : Communauté (Reddit r/netsec)
Axe de veille : Axe 1 — Cybersécurité applicative
Type de veille : Réseaux sociaux et communautés
Date de consultation : 27 octobre 2026

CURRENCY (actualité)                     3 / 5
  Date de publication : il y a ~21 jours (octobre 2026)
  Dernière mise à jour : non applicable (post Reddit)
  L'information est-elle encore valide ? Le post est récent, mais le writeup lié (simonkoeck.com) peut évoluer. La vulnérabilité Google a probablement été corrigée depuis la divulgation.

RELEVANCE (pertinence)                   4 / 5
  Répond à quelle question de veille ? Question 1 de l'Axe 1 : quelles catégories de vulnérabilités touchent les applications web (ici, RCE via session Flask pickle sur Google DevSite).
  Niveau technique adapté ? Élevé — writeup technique détaillé sur une vraie vulnérabilité avec bounty.

AUTHORITY (autorité)                     2 / 5
  Qui écrit ? Le posteur (u/TradeGold6317) est un compte Reddit sans historique vérifiable. L'auteur réel du writeup est Simon Koeck, mais l'identité sur Reddit n'est pas vérifiée. Aucune trace professionnelle confirmée dans le post.
  Qui publie ? Reddit (plateforme) + r/netsec (communauté modérée). La modération de r/netsec filtre le contenu, mais n'authentifie pas les auteurs.

ACCURACY (exactitude)                    3 / 5
  Les affirmations sont-elles sourcées ? Partiellement — le montant du bounty ($90,000) est vérifiable via le programme VRP de Google, mais le post lui-même ne cite pas de source officielle. Le writeup lié est détaillé mais non peer-reviewed.
  Vérifiable ailleurs ? Oui en partie — le programme VRP de Google est public, et d'autres chercheurs peuvent reproduire. Mais la chaîne de vérification passe par un blog personnel.

PURPOSE (intention)                      3 / 5
  Informer, vendre, convaincre, recruter ? Informer et partager de la recherche, mais avec un angle d'auto-promotion (le post dirige vers le blog de l'auteur). Courant sur r/netsec.
  Biais détectables ? Biais d'auto-promotion : le posteur souhaite attirer du trafic vers son writeup. Pas de biais technique détectable, mais l'absence de revue par les pairs réduit la confiance.

TOTAL                                    15 / 25

DÉCISION :  ☐ Retenue   ☑ Retenue avec réserve   ☐ Rejetée
JUSTIFICATION (3 à 5 lignes) :
Post communautaire typique de r/netsec : signal intéressant (RCE réelle avec bounty Google) mais
l'évaluation CRAAP y est délicate, comme prévu par l'énoncé. L'autorité est faible (compte Reddit
non vérifié) et l'exactitude dépend du writeup externe. Utilisable comme signal d'alerte et comme
piste de recherche, mais à recouper avec le programme VRP de Google et avec d'autres sources avant
toute conclusion. Le critère Purpose révèle l'auto-promotion typique des posts de bounty.
```