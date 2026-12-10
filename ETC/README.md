# Provenance des contenus avec c2patool

Dépôt du projet de veille technologique sur **c2patool 0.29.0**, l'outil en ligne de commande du standard C2PA pour signer et vérifier la provenance des contenus numériques. Un README pour reproduire les essais, un wiki pour apprendre et dépanner, un blogue pour comprendre et décider.

[![Build and Deploy](https://github.com/202430022/5SH-202430022/actions/workflows/pages-deploy.yml/badge.svg?branch=main)](https://github.com/202430022/5SH-202430022/actions/workflows/pages-deploy.yml)
[![Qualité de la documentation](https://github.com/202430022/5SH-202430022/actions/workflows/qualite.yml/badge.svg?branch=main)](https://github.com/202430022/5SH-202430022/actions/workflows/qualite.yml)

- Blogue : [202430022.github.io/5SH-202430022](https://202430022.github.io/5SH-202430022/)
- Wiki : [github.com/202430022/5SH-202430022/wiki](https://github.com/202430022/5SH-202430022/wiki)
- Sources de veille : [veille/sources.md](veille/sources.md)
- Expérimentation : [experimentation/](experimentation/)

## Sommaire

- [Prérequis](#prérequis)
- [Démarrage rapide](#démarrage-rapide)
- [Structure du dépôt](#structure-du-dépôt)
- [Fonctionnement](#fonctionnement)
- [Contrôle qualité](#contrôle-qualité)
- [Licences et crédits](#licences-et-crédits)
- [Sources](#sources)

## Prérequis

| Outil | Version |
|---|---|
| Windows | 10 ou 11, 64 bits |
| c2patool | 0.29.0 (`v0.29.0-x86_64-pc-windows-msvc.zip`) |
| Git | Toute version récente |
| OpenSSL | 3.x, seulement pour l'essai du certificat maison |

Rien n'exige de droits administrateur pour les essais de base.

## Démarrage rapide

1. Télécharger l'archive depuis les versions du dépôt officiel : <https://github.com/contentauth/c2patool/releases/tag/v0.29.0>.
2. Décompresser l'archive dans un dossier, par exemple `C:\Tools\c2patool`.
3. Vérifier la version.

    ```powershell
    C:\Tools\c2patool\c2patool\c2patool.exe -V
    ```

4. Lire un fichier d'exemple.

    ```powershell
    C:\Tools\c2patool\c2patool\c2patool.exe sample\C.jpg --info
    ```

5. Signer une image avec le certificat de test fourni.

    ```powershell
    C:\Tools\c2patool\c2patool\c2patool.exe sample\image.jpg -m manifest.json -o signed.jpg
    ```

La sortie attendue contient `signingCredential.untrusted`, car le certificat de test n'est pas approuvé. Ce n'est pas une erreur, c'est le comportement normal.

Le détail des huit essais est dans [le dossier d'expérimentation](experimentation/essais.md).

## Structure du dépôt

```text
5SH-202430022/
├── .github/workflows/
│   ├── pages-deploy.yml
│   └── qualite.yml
└── ETC/
    ├── _config.yml
    ├── _posts/
    ├── _tabs/
    ├── assets/
    ├── veille/
    │   └── sources.md
    ├── experimentation/
    │   ├── fiche-planification.md
    │   ├── journal-de-bord.md
    │   ├── essais.md
    │   └── conclusions.md
    └── README.md
```

## Fonctionnement

c2patool lit un fichier, construit un manifeste, le signe avec un certificat et une clé privée, puis l'incorpore ou l'écrit à côté du fichier. La vérification recalcule les hachages et contrôle la signature.

```mermaid
flowchart LR
  A[Image source] --> B[c2patool]
  C[manifest.json] --> B
  B --> D{Mode}
  D -->|Incorporé| E[Image signée]
  D -->|Sidecar| F[Image + .c2pa]
  E --> G[--info]
  F --> G
  G --> H{Validation}
  H -->|Signé| I[Signature valide]
  H -->|Altéré| J[dataHash.mismatch]
```

## Contrôle qualité

Deux workflows GitHub Actions tournent à chaque envoi :

- `pages-deploy.yml` construit le site Jekyll du dossier `ETC/` et le publie sur GitHub Pages.
- `qualite.yml` vérifie la syntaxe Markdown avec markdownlint et les liens avec lychee, sur le README, les articles et le wiki.

Pour relancer une vérification, ouvrez l'onglet **Actions** du dépôt, choisissez le workflow, puis cliquez sur **Run workflow**. Les deux workflows acceptent aussi un lancement manuel. La dernière exécution doit être verte après la dernière modification.

## Licences et crédits

Le code du site utilise le thème [Chirpy](https://github.com/cotes2020/jekyll-theme-chirpy), publié sous licence MIT. c2patool est publié sous licence Apache 2.0 par la Content Authenticity Initiative.

## Sources

- Dépôt c2patool : <https://github.com/contentauth/c2patool>
- Spécification C2PA 2.1 : <https://c2pa.org/specifications/specifications/2.1/index.html>
- Documentation d'utilisation : <https://github.com/contentauth/c2patool/blob/main/docs/usage.md>
- Documentation de signature : <https://github.com/contentauth/c2patool/blob/main/docs/signing.md>
- Liste des sources de veille : [veille/sources.md](veille/sources.md)
