# Conclusions

c2patool 0.29.0 fait ce qu'il annonce : il lit, signe et vérifie des manifestes C2PA en ligne de commande. L'installation portable sur Windows est un vrai atout. La signature avec le certificat de test est valide mais non approuvée, et c'est le point le plus important : une signature valide n'est pas une signature approuvée.

Forces observées : installation sans droits administrateur, commandes simples, sortie JSON lisible, modes création, parent, sidecar et confiance locale. Difficultés : le chaînage parent demande de placer les ressources au bon endroit, et la confiance exige une ancre externe. Le certificat de test n'est pas approuvé par défaut, ce qui surprend au premier essai.

Cas d'usage pertinents : vérifier la provenance d'une image reçue, signer des contenus d'archive, séparer le manifeste pour les formats qui ne l'acceptent pas en interne. L'outil convient à un usage technique et automatisable, pas à un usage grand public sans interface.

## Critères prévus et résultats

| Critère | Prévu | Obtenu |
|---|---|---|
| H1 installation | Sans admin | Validé |
| H2 lecture | Un manifeste | Validé |
| H3 signature test | Non approuvée | Validé |
| H4 création | Action `c2pa.created` | Validé |
| H5 parent | Deux manifestes | Validé avec adaptation |
| H6 sidecar | Fichier `.c2pa` | Validé |
| H7 altération | Erreur de hachage | Validé |
| H8 certificat maison | État `Trusted` | Validé |

## Avis sur 5

Note : **4 / 5**. L'outil est solide, rapide et bien documenté. La demi-point perdue vient de la confiance : sans liste de confiance et sans interface, la vérification demande de comprendre une notion de cryptographie que l'outil n'explique pas assez. Pour un développeur, c'est un excellent outil. Pour un utilisateur non technique, il faut une couche supplémentaire.
