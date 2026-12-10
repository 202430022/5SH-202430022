# Fiche de planification

Rédigée le **10 décembre 2026**, avant le premier essai. Elle fixe l'objectif, les hypothèses et les critères de succès de l'expérimentation.

## Objectif

Vérifier ce que **c2patool 0.29.0** permet réellement de faire sur un poste Windows, et déterminer si un outil en ligne de commande suffit pour signer et vérifier la provenance d'un fichier image.

## Hypothèses

- H1 : c2patool s'installe sans droits administrateur sur Windows.
- H2 : un fichier livré avec l'outil se lit et se vérifie en une commande.
- H3 : la signature avec le certificat de test produit une signature valide mais non approuvée.
- H4 : le mode `--create` déclare une intention de création sans fichier source.
- H5 : on peut chaîner un fichier parent et un fichier dérivé.
- H6 : le mode sidecar sépare le manifeste du fichier image.
- H7 : une modification d'un octet casse la vérification.
- H8 : un certificat maison peut être approuvé par une ancre de confiance locale.

## Périmètre

Inclus : installation, lecture, signature, création, parent, sidecar, altération, certificat maison. Exclus : vidéo, audio, serveur de signature en ligne, intégration applicative.

## Environnement de test

Choix : installation directe sur le poste Windows 11, sans machine virtuelle ni conteneur. Justification : l'outil est un exécutable portable, sans service ni dépendance système pour les essais de base. Une VM ou un conteneur ajouterait du temps de préparation sans rien apporter. OpenSSL, nécessaire à l'essai avancé sur le certificat, est fourni par WSL déjà présent sur le poste.

## Étapes

1. Télécharger et décompresser l'archive Windows.
2. Vérifier la version.
3. Lire un fichier d'exemple et tester les rapports.
4. Signer avec le certificat de test.
5. Créer un manifeste avec `--create`.
6. Extraire et chaîner un parent.
7. Tester le mode sidecar.
8. Altérer un fichier signé.
9. Signer avec un certificat maison et l'approuver.
10. Provoquer une erreur volontaire et la diagnostiquer avec CRASH.

## Critères de succès

- H1 : la commande `c2patool -V` retourne `c2patool 0.29.0` sans élévation.
- H2 : `c2patool sample/C.jpg --info` affiche un manifeste.
- H3 : la sortie contient `signingCredential.untrusted` et `One manifest`.
- H4 : `--create digitalCapture` produit un fichier avec l'action `c2pa.created`.
- H5 : `--tree` montre deux manifestes après le chaînage.
- H6 : un fichier `.c2pa` accompagne l'image et `--external-manifest` le lit.
- H7 : la sortie contient `assertion.dataHash.mismatch`.
- H8 : `trust --trust_anchors ca.pem` retourne un état `Trusted`.

## Risques et mitigations

| Risque | Mitigation |
|---|---|
| Version différente de 0.29.0 | Vérifier `-V` avant chaque essai, ne pas mettre à jour |
| Certificat de test non approuvé | Résultat attendu, à expliquer dans les observations |
| Essai certificat maison trop long | Limiter à 45 minutes, documenter un échec |
| Erreur bloquante | Appliquer CRASH et la règle des 20 minutes |
| Perte de fichiers | Travailler dans un dossier d'essai dédié |

## Ressources

- Poste Windows 11 x64, Git.
- Archive `v0.29.0-x86_64-pc-windows-msvc.zip`.
- Fichiers d'exemple du dépôt `contentauth/c2patool`.
- OpenSSL 3.5 pour l'essai avancé, dans WSL.

## Écarts

Rédigé après les essais. Trois écarts par rapport au plan :

- Le chaînage parent (essai 5) a demandé de copier les ressources du parent à la racine du dossier de travail, car `-p ./ingredient` ne les trouvait pas. La procédure a été adaptée.
- Le certificat maison (essai 8) a utilisé OpenSSL 3.5 sous WSL, comme prévu, mais a exigé un usage étendu `emailProtection` sur le certificat signataire, non prévu au départ.
- La première signature a échoué à cause d'un fichier JSON encodé avec BOM. L'écriture en UTF-8 sans BOM a corrigé le problème.

Les huit hypothèses ont tout de même été validées.
