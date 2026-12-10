---
title: "c2patool : un bon outil, une confiance qui se mérite"
date: 2026-12-11 09:00:00 -0500
categories: [C2PA, Avis]
tags: [c2pa, c2patool, provenance, avis, signature]
mermaid: true
description: "Avis sur c2patool 0.29.0 après huit essais : forces, faiblesses, comparaison et note sur 5."
---

## Introduction

c2patool est-il un outil utilisable pour signer et vérifier la provenance d'une image, sans dépendre d'un service en ligne ? Après une veille et huit essais, la réponse est oui, avec une réserve importante. L'outil fait bien son travail technique, mais il ne rend pas la confiance automatique. Il faut comprendre ce que l'on vérifie. Voici mon avis, appuyé sur des manipulations réelles avec la version 0.29.0 sur Windows 11.

## Ce que j'ai testé

Huit essais ont couvert l'installation, la lecture, les rapports, la signature avec le certificat de test, la création, le chaînage parent, le mode sidecar, l'altération et le certificat maison. Les commandes et les résultats sont dans [les essais](https://github.com/202430022/5SH-202430022/blob/main/ETC/experimentation/essais.md), et les procédures sont détaillées dans le [wiki](https://github.com/202430022/5SH-202430022/wiki). Chaque essai avait une hypothèse écrite avant de commencer. Cet avis fait suite à [l'article de veille]({% post_url 2026-12-10-c2pa-c2patool-veille %}).

## Forces

**Installation simple et portable.** L'essai 1 a suffi : télécharger l'archive, la décompresser, lancer `c2patool -V`. Aucun droit administrateur, aucun service à configurer. Sur un poste de laboratoire ou une machine d'analyse, c'est un avantage réel.

**Lecture immédiate d'un fichier.** L'essai 2 montre que `--info` donne un résumé clair en une commande, avec la taille du manifeste et les problèmes de validation. `--tree` aide à visualiser la structure sans lire du JSON brut.

**Modes variés et cohérents.** Les essais 3 à 6 couvrent la signature, la création, le parent et le sidecar. Chaque mode répond à un besoin distinct, et les options restent lisibles. Le mode `--create` avec `digitalCapture` déclare une intention sans fichier source, ce qui est pratique pour une capture.

**Détection fiable de l'altération.** L'essai 7 est le plus convaincant : modifier un seul octet suffit à produire `assertion.dataHash.mismatch`. La vérification fait exactement ce qu'on attend d'elle.

## Faiblesses

**La confiance n'est pas automatique.** C'est la réserve principale. L'essai 3 produit une signature valide mais marquée `signingCredential.untrusted`, parce que le certificat de test n'est pas approuvé. Rien dans la sortie ne dit clairement « ceci est normal pour un test ». Un débutant peut croire à une erreur alors que c'est le comportement attendu.

**Le chaînage parent demande de l'attention.** L'essai 5 a échoué au premier essai avec `resource not found`. Il a fallu copier les ressources du parent à la racine du dossier de travail pour que `-p` fonctionne. Le message d'erreur indique le fichier manquant, mais pas la règle de placement.

**La confiance locale dépend de l'utilisateur.** L'essai 8 montre qu'il faut fournir soi-même une ancre de confiance (`trust --trust_anchors`) pour passer à l'état `Trusted`. C'est logique, mais cela suppose de savoir créer une autorité de certification. Sans cela, l'outil reste en « non approuvé ».

**Pas d'interface.** Les huit essais se font en ligne de commande, sans interface graphique. Un utilisateur non technique doit passer par un terminal, ce qui limite l'usage grand public.

## Retour sur la veille

La veille annonçait que la confiance repose sur une liste de certificats reconnus. Les essais confirment ce point : la validité cryptographique et l'approbation sont deux choses différentes. La veille disait aussi que la technologie ne juge pas la vérité d'une image, seulement son origine. L'essai 7 le montre : on détecte une modification, pas une intention.

## Comparaison

Les critères de comparaison sont fixés avant le tableau : installation, formats pris en charge, signature C2PA, vérification, gestion de la confiance, coût et automatisation.

| Critère | c2patool 0.29.0 | Adobe Content Credentials | ExifTool |
|---|---|---|---|
| Installation | Portable, sans admin | Intégré aux produits Adobe | Portable, sans admin |
| Formats | Image, audio, vidéo | Surtout image et vidéo | Très large |
| Signature C2PA | Oui | Oui, via l'écosystème | Non |
| Vérification | Oui, ligne de commande | Oui, interface | Métadonnées seulement |
| Confiance | Ancre fournie par l'utilisateur | Liste gérée par l'éditeur | Sans objet |
| Coût | Gratuit, open source | Selon l'abonnement | Gratuit, open source |
| Automatisation | Excellente | Limitée hors écosystème | Excellente |

Les critères ont été fixés avant le tableau. c2patool se distingue par l'automatisation et le coût. Adobe offre une interface et une liste de confiance gérée, au prix d'un écosystème fermé. ExifTool lit des métadonnées mais ne signe pas de manifeste C2PA.

```mermaid
flowchart LR
  A[Fichier image] --> B[c2patool signe]
  B --> C[Manifeste C2PA]
  C --> D{Vérification}
  D -->|Signé| E[Signature valide]
  E -->|Certificat reconnu| F[Approuvé]
  E -->|Certificat inconnu| G[Non approuvé]
```

## Pour quel contexte

Situation recommandée : une équipe de gestion d'archives numériques qui reçoit des images de plusieurs fournisseurs et doit vérifier leur origine avant diffusion. c2patool s'intègre dans un script de contrôle en lot, signe les fichiers produits et signale ceux dont la signature est absente ou non approuvée. Le coût nul et l'automatisation en font un bon choix pour ce contexte.

Situation déconseillée : un service de communication qui veut un bouton « vérifier » dans un navigateur pour des utilisateurs non techniques. L'outil n'a pas d'interface, et l'interprétation de `signingCredential.untrusted` demande une formation. Dans ce cas, il faut le combiner à une interface ou choisir une solution grand public.

## Avis

Note : **4 / 5**.

Limites de cette note : elle porte sur un usage technique et sur huit essais, pas sur tous les formats. L'essai certificat maison a réussi, mais il a demandé OpenSSL, ce qui sort du périmètre d'un utilisateur novice. La note serait plus basse pour un public non technique et plus haute pour une équipe d'automatisation.

En une phrase : c2patool signe et vérifie bien, mais une signature valide n'est pas une signature approuvée, et c'est à l'utilisateur de fournir la confiance.

## Sources et références

- Spécification C2PA 2.1 : <https://c2pa.org/specifications/specifications/2.1/index.html>
- Dépôt c2patool : <https://github.com/contentauth/c2patool>
- Documentation de signature : <https://github.com/contentauth/c2patool/blob/main/docs/signing.md>
- Content Authenticity Initiative : <https://contentauthenticity.org/>
