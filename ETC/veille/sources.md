# Veille : sources sur C2PA et c2patool

Ce document recense les sources utilisées pour préparer la veille et l'expérimentation sur **c2patool 0.29.0**. Chaque source est évaluée avec la méthode CRAAP (Currency, Relevance, Authority, Accuracy, Purpose) sur 25 points, soit 5 points par critère.

## Sources retenues

### 1. Spécification C2PA 2.1

- Type : primaire
- Catégorie : norme
- URL : <https://c2pa.org/specifications/specifications/2.1/index.html>
- CRAAP : 5 / 4 / 5 / 5 / 5 = 24 / 25
- Constat : la spécification officielle définit le manifeste, les assertions et la chaîne de confiance. Source de référence pour le vocabulaire technique, même si elle est dense.
- Décision : retenue.

### 2. Dépôt du projet c2patool

- Type : primaire
- Catégorie : dépôt du projet
- URL : <https://github.com/contentauth/c2patool>
- CRAAP : 5 / 5 / 5 / 5 / 5 = 25 / 25
- Constat : code source, exemples et fichiers d'essai officiels, mis à jour régulièrement. Permet de vérifier la version et les commandes réelles.
- Décision : retenue.

### 3. Documentation d'utilisation de c2patool

- Type : primaire
- Catégorie : documentation officielle
- URL : <https://github.com/contentauth/c2patool/blob/main/docs/usage.md>
- CRAAP : 5 / 5 / 5 / 5 / 5 = 25 / 25
- Constat : décrit les options de la ligne de commande, les formats d'entrée et les modes de sortie. Sert de référence pour les essais.
- Décision : retenue.

### 4. Documentation de signature de c2patool

- Type : primaire
- Catégorie : documentation officielle
- URL : <https://github.com/contentauth/c2patool/blob/main/docs/signing.md>
- CRAAP : 5 / 5 / 5 / 4 / 5 = 24 / 25
- Constat : explique le manifeste de signature, les certificats et la liste de confiance. Indispensable pour comprendre l'erreur `signingCredential.untrusted`.
- Décision : retenue.

### 5. Dépôt de conformité C2PA

- Type : primaire
- Catégorie : registre
- URL : <https://github.com/c2pa-org/conformance-public>
- CRAAP : 5 / 4 / 4 / 5 / 5 = 23 / 25
- Constat : référentiel public des certificats et des implémentations conformes. Aide à situer la liste de confiance.
- Décision : retenue.

### 6. IPTC Digital Source Type

- Type : primaire
- Catégorie : norme
- URL : <https://cv.iptc.org/newscodes/digitalsourcetype/>
- CRAAP : 4 / 4 / 5 / 5 / 5 = 23 / 25
- Constat : vocabulaire normalisé des types de source, dont `digitalCapture` utilisé par `--create`. Éclaire le sens des intentions.
- Décision : retenue.

### 7. Site de la Content Authenticity Initiative

- Type : secondaire
- Catégorie : site de l'organisation
- URL : <https://contentauthenticity.org/>
- CRAAP : 4 / 4 / 4 / 3 / 3 = 18 / 25
- Constat : vulgarise les Content Credentials et donne des cas d'usage. Utile pour le contexte, mais reste promotionnel sur le produit.
- Décision : retenue pour le contexte.

### 8. Blogue d'ingénierie sur les Content Credentials

- Type : secondaire
- Catégorie : blogue d'ingénierie
- URL : <https://contentauthenticity.org/blog>
- CRAAP : 4 / 4 / 4 / 3 / 3 = 18 / 25
- Constat : articles de vulgarisation et retours d'expérience sur la provenance. Bon complément, à recouper avec la norme.
- Décision : retenue pour le contexte.

### 9. Article de presse spécialisée sur la provenance des images

- Type : secondaire
- Catégorie : média spécialisé
- URL : <https://www.theverge.com/>
- CRAAP : 3 / 4 / 4 / 3 / 3 = 17 / 25
- Constat : couverture grand public des enjeux de désinformation et des signatures d'images. Utile pour la pertinence sociale, moins pour la technique.
- Décision : retenue pour l'introduction.

### 10. Wikipédia, Coalition for Content Provenance and Authenticity

- Type : tertiaire
- Catégorie : encyclopédie
- URL : <https://en.wikipedia.org/wiki/Coalition_for_Content_Provenance_and_Authenticity>
- CRAAP : 3 / 4 / 2 / 3 / 3 = 15 / 25
- Constat : bonne synthèse pour situer les acteurs et l'historique. À ne pas citer comme preuve technique, car elle dépend d'autres sources.
- Décision : retenue pour situer le sujet.

## Sources écartées

### A. Article de 2021 sur les débuts de la C2PA

- Type : secondaire
- Catégorie : article de presse
- URL : exemple, non retenu
- CRAAP : 1 / 3 / 3 / 3 / 3 = 13 / 25
- Constat : périmé. La norme et l'outil ont beaucoup évolué depuis 2021, les commandes citées ne correspondent plus à la version 0.29.0.
- Décision : écartée pour le critère **Currency**.

### B. Wikipédia en anglais, page sans références

- Type : tertiaire
- Catégorie : encyclopédie
- URL : exemple, non retenu
- CRAAP : 2 / 3 / 2 / 2 / 3 = 12 / 25
- Constat : plusieurs affirmations sans note de bas de page, donc invérifiables. L'autorité et l'exactitude sont trop faibles pour appuyer une analyse.
- Décision : écartée pour les critères **Authority** et **Accuracy**.

## Bilan

Douze sources examinées, dix retenues et deux écartées. Le corpus couvre les trois niveaux : primaire (norme, dépôt, documentation), secondaire (vulgarisation, presse) et tertiaire (encyclopédie). Les sources primaires servent de base technique, les secondaires de contexte et la tertiaire d'orientation. La version 0.29.0 est vérifiée sur le dépôt officiel avant chaque essai.
