---
title: "C2PA et c2patool : signer la provenance des images"
date: 2026-12-10 09:00:00 -0500
categories: [C2PA, Veille]
tags: [c2pa, c2patool, provenance, veille, images]
pin: true
mermaid: true
description: "Veille sur C2PA et c2patool 0.29.0 : pourquoi la provenance des contenus compte, ce que disent les sources et ce que je vais vérifier."
---

Une image circule. Elle a peut-être été prise par un téléphone, retouchée, recadrée, puis republiée dix fois. À chaque étape, quelqu'un peut affirmer n'importe quoi sur son origine. Le standard C2PA (Coalition for Content Provenance and Authenticity) propose une réponse : attacher à un fichier un manifeste signé qui raconte son histoire, et rendre ce manifeste vérifiable par n'importe qui. Cet article présente la veille menée sur **c2patool 0.29.0**, l'outil en ligne de commande qui implémente ce standard, et annonce l'expérimentation qui suit.

## Pourquoi cette technologie

### Nouveauté

Le standard C2PA est récent et continue d'évoluer. La version 2.1 de la spécification est publiée, et l'outil c2patool suit son rythme de versions. Les géants de la photo et de l'édition commencent à intégrer ces signatures dans leurs produits, ce qui en fait un sujet d'actualité plutôt qu'un sujet de manuel.

### Pertinence

La désinformation visuelle est un problème concret. Une signature de provenance ne prouve pas qu'une image dit la vérité, mais elle permet de savoir qui l'a produite, quand, et avec quelles modifications. Pour un média, une archive ou une plateforme, c'est une brique utile. Le sujet touche donc à la fois la technique et la société.

### Faisabilité

L'outil se présente comme un exécutable portable. Il n'exige ni serveur ni compte en ligne pour un essai local. Avec les fichiers d'exemple fournis dans le dépôt, on peut signer et vérifier en quelques minutes. La barrière d'entrée est basse, ce qui rend le sujet réaliste dans le temps d'un travail de session.

### Accessibilité

La documentation officielle est en anglais et suppose une certaine familiarité avec la cryptographie. Les notions de certificat, de liste de confiance et de chaîne de provenance ne sont pas évidentes au premier abord. C'est justement ce qui rend la veille utile : il faut traduire, expliquer et vérifier par la pratique.

## Ce que dit la veille

La spécification C2PA définit un manifeste composé d'assertions et d'une signature. Le manifeste décrit les actions appliquées à un fichier, par exemple une modification ou une création. La signature garantit que le manifeste n'a pas été altéré après coup. La confiance, elle, dépend d'une liste de certificats reconnus : un manifeste peut être parfaitement valide et pourtant non approuvé si son certificat n'est pas dans cette liste.

Le dépôt officiel de c2patool montre un outil qui lit un fichier, affiche un rapport JSON, ajoute un manifeste et vérifie le résultat. La documentation de signature explique comment fournir un certificat et une clé privée. Elle précise aussi que le certificat fourni avec les exemples est destiné aux tests et qu'il n'est pas approuvé.

Les sources secondaires insistent sur l'usage : les Content Credentials visent à restaurer la confiance dans les contenus numériques. Elles rappellent que la technologie ne dit pas si une image est vraie, seulement d'où elle vient et ce qu'on lui a fait. Cette nuance revient souvent et mérite d'être répétée.

La source tertiaire, Wikipédia, situe les acteurs : la C2PA réunit des entreprises des médias, de la tech et de l'édition. Elle aide à comprendre l'écosystème, mais elle ne remplace pas la spécification pour les détails techniques.

Qui la développe : la coalition C2PA rassemble des acteurs des médias, de la tech et de l'édition, et l'outil c2patool est maintenu par la Content Authenticity Initiative. État actuel : la spécification en est à la version 2.1 et l'outil à la version 0.29.0, publiée en novembre 2026, avec un dépôt toujours actif. Solutions de rechange : les métadonnées Exif et XMP, qui décrivent l'appareil et les réglages mais ne sont pas signées, le filigrane numérique, qui résiste à la copie mais pas à un recadrage, et les registres sur chaîne de blocs, plus lourds à mettre en place.

## Les sources

Douze sources ont été examinées avec la méthode CRAAP. Dix sont retenues.

| Source | Type | Catégorie | CRAAP | Décision |
|---|---|---|---|---|
| Spécification C2PA 2.1 | primaire | norme | 24 / 25 | retenue |
| Dépôt c2patool | primaire | dépôt du projet | 25 / 25 | retenue |
| Documentation d'utilisation | primaire | documentation officielle | 25 / 25 | retenue |
| Documentation de signature | primaire | documentation officielle | 24 / 25 | retenue |
| Registre de conformité C2PA | primaire | registre | 23 / 25 | retenue |
| Vocabulaire IPTC | primaire | norme | 23 / 25 | retenue |
| Content Authenticity Initiative | secondaire | site de l'organisation | 18 / 25 | retenue |
| Blogue d'ingénierie | secondaire | blogue | 18 / 25 | retenue |
| Article de presse spécialisée | secondaire | média spécialisé | 17 / 25 | retenue |
| Wikipédia, C2PA | tertiaire | encyclopédie | 15 / 25 | retenue |
| BBC, Project Origin (2021) | secondaire | média spécialisé | 16 / 25 | écartée |
| Wired, contenu commandité | secondaire | contenu commandité | 14 / 25 | écartée |

Le détail des constats est consigné dans [le fichier des sources](https://github.com/202430022/5SH-202430022/blob/main/ETC/veille/sources.md).

## Les sources écartées

Deux sources ont été rejetées. Un article de la BBC de 2021 sur Project Origin est trop ancien : il précède la spécification 2.1 et la version 0.29.0, et son vocabulaire ne correspond plus à l'outil actuel. C'est un problème de **Currency**. Un contenu commandité de Wired a été écarté pour son **Purpose** : il est publié dans un espace sponsorisé, sans référence vérifiable, et son but est promotionnel.

## Ce que je vais vérifier

La veille laisse une question ouverte : que se passe-t-il vraiment quand on signe un fichier avec c2patool, et que signifie « valide mais non approuvé » ? L'expérimentation va tester huit points :

1. l'installation sans droits administrateur ;
2. la lecture d'un manifeste existant ;
3. les différents rapports ;
4. la signature avec le certificat de test ;
5. la création d'un manifeste ;
6. le chaînage d'un fichier parent et d'un dérivé ;
7. le mode sidecar ;
8. l'altération et le certificat maison.

Chaque essai sera comparé à une hypothèse écrite avant de commencer. Les erreurs seront documentées avec la méthode CRASH. Les résultats et l'avis complet sont dans [l'article d'avis]({% post_url 2026-12-11-c2pa-c2patool-avis %}).

## Sources et références

- Spécification C2PA 2.1 : <https://c2pa.org/specifications/specifications/2.1/index.html>
- Dépôt c2patool : <https://github.com/contentauth/c2patool>
- Documentation d'utilisation : <https://github.com/contentauth/c2patool/blob/main/docs/usage.md>
- Documentation de signature : <https://github.com/contentauth/c2patool/blob/main/docs/signing.md>
- IPTC Digital Source Type : <https://cv.iptc.org/newscodes/digitalsourcetype/>
- Content Authenticity Initiative : <https://contentauthenticity.org/>
- Wikipédia, C2PA : <https://en.wikipedia.org/wiki/Coalition_for_Content_Provenance_and_Authenticity>
