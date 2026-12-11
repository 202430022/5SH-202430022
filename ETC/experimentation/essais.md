# Essais

Huit essais menés le **10 décembre 2026** avec c2patool 0.29.0 sur Windows 11 x64. Six essais couvrent les fonctionnalités de base. Deux essais, le chaînage parent et le certificat maison, portent sur des fonctionnalités avancées ou peu documentées. Les commandes partent d'un dossier de travail contenant le sous-dossier `sample/` fourni avec l'outil.

## Tableau récapitulatif

| # | Objectif | Niveau | Hypothèse | Résultat |
|---|---|---|---|---|
| 1 | Version et lecture | base | H1, H2 | Réussi |
| 2 | Rapports détaillés | base | H2 | Réussi |
| 3 | Signature avec certificat de test | base | H3 | Réussi, non approuvé |
| 4 | Intention de création | base | H4 | Réussi |
| 5 | Parent et dérivé | avancé | H5 | Réussi avec adaptation |
| 6 | Sidecar | base | H6 | Réussi |
| 7 | Altération | base | H7 | Réussi |
| 8 | Certificat maison | avancé | H8 | Réussi |

## Essai 1 : version et lecture

- Objectif : confirmer la version et lire un manifeste existant.
- Commande : `c2patool -V` puis `c2patool sample/C.jpg`.
- Attendu : version 0.29.0 et un rapport JSON.
- Obtenu : `c2patool 0.29.0`, puis un JSON avec `active_manifest` et `manifests`.
- Observation : l'outil est portable, aucune installation système ni droits administrateur n'ont été nécessaires. H1 et H2 validées.

## Essai 2 : rapports détaillés

- Objectif : comparer les quatre formes de rapport.
- Commandes :
  - `c2patool sample/C.jpg --info`
  - `c2patool sample/C.jpg -d`
  - `c2patool sample/C.jpg --tree`
  - `c2patool sample/C.jpg --certs`
- Attendu : résumé, détail, arbre et certificats.
- Obtenu : `--info` affiche la taille du manifeste (36,46 % du fichier), l'erreur `signingCredential.untrusted` et `One manifest`. `--tree` montre deux assertions : `stds.schema-org.CreativeWork` et `c2pa.actions.v2`.

![Sortie de c2patool sample/C.jpg --info](images/essai-02-info.png)

- Observation : `--info` suffit pour un contrôle rapide, `--tree` aide à comprendre la structure.

## Essai 3 : signature avec certificat de test

- Objectif : signer une image avec le certificat fourni.
- Manifeste : `manifest.json` avec `alg: es256`, `sample/es256_certs.pem` et `sample/es256_private.key`.
- Commande : `c2patool sample/image.jpg -m manifest.json -o signed.jpg`.
- Attendu : signature valide mais non approuvée.
- Obtenu : fichier `signed.jpg`, puis `--info` affiche `signingCredential.untrusted` et `One manifest`.

![Sortie de la signature et de la verification](images/essai-03-signature.png)

- Observation : H3 validée. La signature est techniquement valide, mais le certificat de test n'est pas sur une liste de confiance. Ce n'est pas un échec, c'est le comportement attendu.

## Essai 4 : intention de création

- Objectif : déclarer une création sans fichier source.
- Commande : `c2patool sample/image.jpg -m create.json --create digitalCapture -o created.jpg`.
- Attendu : une action `c2pa.created`.
- Obtenu : `created.jpg` avec `--create` et signature par la clé de développement par défaut. L'outil affiche un avertissement : clé de développement, valide pour le développement seulement.
- Observation : H4 validée. Le type `digitalCapture` vient du vocabulaire IPTC.

## Essai 5 : parent et dérivé

- Objectif : chaîner une image source et une image modifiée.
- Commandes :
  - `c2patool signed.jpg --ingredient --output ./ingredient`
  - `c2patool sample/image.jpg -m manifest.json -p ./ingredient -o derived.jpg -f`
- Attendu : deux manifestes liés.
- Obtenu : `--ingredient` produit `ingredient.json`, `manifest_data.c2pa` et une vignette. Le premier essai de `-p` échoue avec `resource not found` car les fichiers du parent sont attendus à la racine du dossier de travail. Après copie des fichiers, `derived.jpg` contient deux manifestes et `--tree` affiche le parent imbriqué.
- Observation : H5 validée avec une adaptation. Le message d'erreur a été documenté et corrigé.

## Essai 6 : sidecar

- Objectif : séparer le manifeste du fichier image.
- Commande : `c2patool sample/image.jpg -s -m manifest.json -o sidecar_signed.jpg`.
- Attendu : un fichier `.c2pa` à côté de l'image.
- Obtenu : `sidecar_signed.jpg` et `sidecar_signed.c2pa`. La commande `c2patool sidecar_signed.jpg --external-manifest sidecar_signed.c2pa` lit le manifeste sans le chercher dans l'image.
- Observation : H6 validée. Utile pour les formats qui ne supportent pas l'incorporation.

## Essai 7 : altération

- Objectif : vérifier qu'une modification casse la preuve.
- Commande : inversion d'un octet à 70 % du fichier `signed.jpg` avec PowerShell, puis `c2patool tampered.jpg --info`.
- Attendu : une erreur de hachage.
- Obtenu : `assertion.dataHash.mismatch` en plus de `signingCredential.untrusted`.

![Verification apres alteration du fichier](images/essai-07-alteration.png)

- Observation : H7 validée. La vérification détecte bien la modification. Un ré-encodage complet de l'image retire aussi le manifeste : `No C2PA Manifests`.

## Essai 8 : certificat maison

- Objectif : signer avec un certificat auto-signé et l'approuver localement.
- Commandes : création d'une autorité de certification et d'un certificat signataire avec OpenSSL 3.5 dans WSL, signature avec `own.json`, puis `c2patool signed_own.jpg trust --trust_anchors ca.pem`.
- Attendu : un état de confiance local.
- Obtenu : avant approbation, `signingCredential.untrusted`. Après `trust --trust_anchors`, la sortie contient `signingCredential.trusted` et `validation_state: Trusted`.
- Observation : H8 validée. La confiance dépend d'une ancre fournie par l'utilisateur, pas de l'outil seul.

## Erreur volontaire : sortie au mauvais format

- Objectif : provoquer une erreur et la diagnostiquer avec CRASH.
- Commande : `c2patool sample/image.jpg -m manifest.json -o signed.png`.
- Attendu : un fichier PNG signé.
- Obtenu : erreur `Error: Output type must match source type`.
- Observation : l'outil refuse d'écrire un JPEG dans un conteneur PNG. Diagnostic CRASH : message collecté et recopié, documentation de sortie relue, question reformulée, recherche du message dans le dépôt, puis contournement en gardant l'extension `.jpg`. La règle des 20 minutes a été appliquée avant de changer d'approche. Le cas est aussi documenté dans le [journal de bord](journal-de-bord.md) et dans le wiki, page « Extension de sortie invalide ».

## Conclusion des essais

Les huit hypothèses sont validées. Deux essais ont demandé une adaptation : le chaînage parent, qui exige les fichiers du parent à la racine, et le certificat maison, qui dépend d'OpenSSL. Les erreurs rencontrées sont documentées dans le journal de bord et dans les pages de dépannage du wiki.
