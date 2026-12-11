# Journal de bord

Une entrée par séance. Les messages d'erreur sont recopiés tels quels dans un bloc de texte.

## 10 décembre 2026, séance 1, installation et lecture

Actions :

- Téléchargement de `v0.29.0-x86_64-pc-windows-msvc.zip`.
- Décompression dans `C:\Tools\c2patool`.
- Copie des fichiers `sample/` dans un dossier de travail `ETC-lab`.

Réussites :

- `c2patool -V` retourne `c2patool 0.29.0`.
- `c2patool sample/C.jpg --info` affiche un manifeste.

Échec :

- La première inspection a échoué car le chemin du dossier de travail n'était pas le bon.

```text
Error: Le chemin d'accès spécifié est introuvable. (os error 3)
```

Diagnostic : le terminal n'était pas dans le dossier de travail. Correction : se placer dans `ETC-lab` avant la commande.

Prochaine étape : tester les rapports détaillés.

## 10 décembre 2026, séance 2, signature

Actions :

- Écriture de `manifest.json` avec le certificat de test.
- Signature de `sample/image.jpg`.

Réussites :

- `signed.jpg` est créé.
- `--info` confirme `signingCredential.untrusted`.

Échec :

- La première signature a échoué à cause d'un fichier JSON mal encodé (BOM).

```text
Error: reading manifest configuration
Caused by:
    expected value at line 1 column 1
```

Diagnostic : l'encodage UTF-8 avec BOM perturbe la lecture. Correction : écrire le fichier en UTF-8 sans BOM.

Prochaine étape : essayer `--create` et le chaînage parent.

## 10 décembre 2026, séance 3, création et parent

Actions :

- `--create digitalCapture` avec un manifeste minimal.
- Extraction d'un ingrédient avec `--ingredient`.

Réussites :

- `created.jpg` est signé avec la clé de développement.
- `ingredient/` contient `ingredient.json`, `manifest_data.c2pa` et une vignette.

Échec volontaire, extension de sortie :

```text
Error: Output type must match source type
```

Diagnostic : on ne peut pas écrire un JPEG d'entrée vers une sortie `.png`. Correction : garder la même extension. L'erreur est reproduite volontairement pour la documenter.

Échec, chaînage parent :

```text
Error: embedding manifest
Caused by:
    resource not found: \\?\...\manifest_data.c2pa
```

Diagnostic : le chemin `-p ./ingredient` est traité comme un dossier, mais les ressources internes sont cherchées à la racine. Correction : copier `manifest_data.c2pa` et la vignette à la racine du dossier de travail, puis relancer.

Prochaine étape : sidecar et altération.

## 10 décembre 2026, séance 4, sidecar et altération

Actions :

- Signature en mode sidecar avec `-s`.
- Inversion d'un octet dans `signed.jpg`.

Réussites :

- `sidecar_signed.c2pa` accompagne `sidecar_signed.jpg`.
- `--external-manifest` lit le manifeste séparé.
- L'altération produit `assertion.dataHash.mismatch`.

Observation : un ré-encodage complet de l'image retire le manifeste, `--info` affiche `No C2PA Manifests`.

Prochaine étape : certificat maison.

## 10 décembre 2026, séance 5, certificat maison, dépannage CRASH

Actions :

- Création d'une autorité de certification et d'un certificat signataire avec OpenSSL 3.5 dans WSL.
- Signature avec `own.json`.
- Approbation avec `trust --trust_anchors ca.pem`.

Réussites :

- Avant approbation : `signingCredential.untrusted`.
- Après approbation : `signingCredential.trusted` et `validation_state: Trusted`.

Dépannage CRASH, cas de l'erreur de sortie :

- **C**ollect : message complet noté, `Error: Output type must match source type`.
- **R**ead : relecture de `docs/usage.md`, section sur les formats de sortie.
- **A**sk : question reformulée, peut-on changer de format à l'écriture.
- **S**earch : recherche du message exact dans le dépôt et les issues.
- **H**elp : demande à un pair, puis contournement en gardant la même extension.

Application de la règle des 20 minutes : après 20 minutes sans progrès sur une piste, la source ou l'approche a changé. Aucune piste n'a été poursuivie plus de 20 minutes d'affilée sans résultat.

Prochaine étape : rédiger les conclusions.
