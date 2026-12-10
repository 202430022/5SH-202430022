# Veille : sources sur C2PA et c2patool

Ce document recense les sources utilisées pour préparer la veille et l'expérimentation sur **c2patool 0.29.0**. Chaque source est évaluée avec la méthode CRAAP (Currency, Relevance, Authority, Accuracy, Purpose) sur 25 points, soit 5 points par critère. Pour chaque source, un constat court justifie chaque note.

## Sources retenues

### 1. Spécification C2PA 2.1

- Type : primaire
- Catégorie : norme
- URL : <https://c2pa.org/specifications/specifications/2.1/index.html>
- Currency, 5 : version 2.1 courante, publiée en 2026.
- Relevance, 4 : couvre tout le standard, pas seulement l'outil.
- Authority, 5 : document officiel de la coalition C2PA.
- Accuracy, 5 : référence normative, relue par les membres.
- Purpose, 5 : informer, sans promotion d'un produit.
- Total : 24 / 25. Décision : retenue.

### 2. Dépôt du projet c2patool

- Type : primaire
- Catégorie : dépôt du projet
- URL : <https://github.com/contentauth/c2patool>
- Currency, 5 : version 0.29.0 publiée le 12 novembre 2026.
- Relevance, 5 : code, exemples et fichiers d'essai de l'outil.
- Authority, 5 : dépôt officiel maintenu par la Content Authenticity Initiative.
- Accuracy, 5 : le code fait foi, les fichiers d'essai sont fournis.
- Purpose, 5 : développer et documenter, sans but commercial direct.
- Total : 25 / 25. Décision : retenue.

### 3. Documentation d'utilisation de c2patool

- Type : primaire
- Catégorie : documentation officielle
- URL : <https://github.com/contentauth/c2patool/blob/main/docs/usage.md>
- Currency, 5 : alignée sur la version courante du dépôt.
- Relevance, 5 : décrit les options exactes utilisées dans les essais.
- Authority, 5 : documentation officielle du projet.
- Accuracy, 5 : exemples vérifiés par la pratique.
- Purpose, 5 : expliquer l'usage, sans publicité.
- Total : 25 / 25. Décision : retenue.

### 4. Documentation de signature de c2patool

- Type : primaire
- Catégorie : documentation officielle
- URL : <https://github.com/contentauth/c2patool/blob/main/docs/signing.md>
- Currency, 5 : suit la version courante.
- Relevance, 5 : explique le manifeste de signature et la confiance.
- Authority, 5 : documentation officielle.
- Accuracy, 4 : certains détails de confiance renvoient à des notions externes.
- Purpose, 5 : expliquer sans promotion.
- Total : 24 / 25. Décision : retenue.

### 5. Dépôt de conformité C2PA

- Type : primaire
- Catégorie : registre
- URL : <https://github.com/c2pa-org/conformance-public>
- Currency, 5 : registre tenu à jour.
- Relevance, 4 : concerne la conformité, pas directement l'outil.
- Authority, 4 : dépôt communautaire de la coalition.
- Accuracy, 5 : référentiel public des certificats.
- Purpose, 5 : informer la communauté.
- Total : 23 / 25. Décision : retenue.

### 6. IPTC Digital Source Type

- Type : primaire
- Catégorie : norme
- URL : <https://cv.iptc.org/newscodes/digitalsourcetype/>
- Currency, 4 : vocabulaire stable, mis à jour ponctuellement.
- Relevance, 4 : éclaire le type `digitalCapture` de `--create`.
- Authority, 5 : norme IPTC.
- Accuracy, 5 : liste officielle des codes.
- Purpose, 5 : normaliser, sans promotion.
- Total : 23 / 25. Décision : retenue.

### 7. Site de la Content Authenticity Initiative

- Type : secondaire
- Catégorie : site de l'organisation
- URL : <https://contentauthenticity.org/>
- Currency, 4 : contenus récents, mais parfois sans date.
- Relevance, 4 : vulgarise les Content Credentials.
- Authority, 4 : organisation porteuse, donc partie prenante.
- Accuracy, 3 : les cas d'usage sont choisis pour convaincre.
- Purpose, 3 : promotion de l'écosystème.
- Total : 18 / 25. Décision : retenue pour le contexte.

### 8. Blogue d'ingénierie sur les Content Credentials

- Type : secondaire
- Catégorie : blogue d'ingénierie
- URL : <https://contentauthenticity.org/blog>
- Currency, 4 : articles récents.
- Relevance, 4 : retours d'expérience proches du sujet.
- Authority, 4 : auteurs identifiés, liés à l'organisation.
- Accuracy, 3 : vulgarisation, peu de détails vérifiables.
- Purpose, 3 : valoriser la technologie.
- Total : 18 / 25. Décision : retenue pour le contexte.

### 9. Article de presse spécialisée sur la provenance des images

- Type : secondaire
- Catégorie : média spécialisé
- URL : <https://www.theverge.com/>
- Currency, 3 : couverture datée, à recouper.
- Relevance, 4 : traite de la désinformation visuelle.
- Authority, 4 : média reconnu.
- Accuracy, 3 : vulgarisation, chiffres parfois approximatifs.
- Purpose, 3 : informer un large public, avec accroche.
- Total : 17 / 25. Décision : retenue pour l'introduction.

### 10. Wikipédia, Coalition for Content Provenance and Authenticity

- Type : tertiaire
- Catégorie : encyclopédie
- URL : <https://en.wikipedia.org/wiki/Coalition_for_Content_Provenance_and_Authenticity>
- Currency, 3 : page modifiée irrégulièrement.
- Relevance, 4 : situe les acteurs et l'historique.
- Authority, 2 : auteurs anonymes, pas d'expertise garantie.
- Accuracy, 3 : dépend des références citées, variables.
- Purpose, 3 : synthèse encyclopédique, neutre en principe.
- Total : 15 / 25. Décision : retenue pour situer le sujet.

## Sources écartées

### A. Article de 2021 sur les débuts de la C2PA

- Type : secondaire
- Catégorie : article de presse
- URL : exemple, non retenu
- Currency, 1 : périmé, la norme et l'outil ont changé depuis.
- Relevance, 3 : sujet proche, mais commandes obsolètes.
- Authority, 3 : média connu.
- Accuracy, 3 : exact à sa date, faux aujourd'hui.
- Purpose, 3 : informer.
- Total : 13 / 25. Décision : écartée pour le critère **Currency**.

### B. Wikipédia en anglais, page sans références

- Type : tertiaire
- Catégorie : encyclopédie
- URL : exemple, non retenu
- Currency, 2 : page peu suivie.
- Relevance, 3 : sujet connexe.
- Authority, 2 : aucun auteur identifiable.
- Accuracy, 2 : plusieurs affirmations sans note de bas de page.
- Purpose, 3 : synthèse encyclopédique.
- Total : 12 / 25. Décision : écartée pour les critères **Authority** et **Accuracy**.

## Bilan

Douze sources examinées, dix retenues et deux écartées. Le corpus couvre les trois niveaux : primaire (norme, dépôt, documentation), secondaire (vulgarisation, presse) et tertiaire (encyclopédie). Les sources primaires servent de base technique, les secondaires de contexte et la tertiaire d'orientation. La version 0.29.0 est vérifiée sur le dépôt officiel avant chaque essai.
