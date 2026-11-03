# TP03 — Plan de présentation : Panda3D

**Durée :** 15 minutes  
**Format :** démonstration courte + analyse  
**Support :** ce plan, la démo `Recherche_tests/code/main.py` et les captures
`Recherche_tests/captures/`.

---

## Minutage

| Temps | Section | Contenu |
|---|---|---|
| 0:00 – 1:00 | Accroche | Qui je suis, techno évaluée, ce que je vais montrer |
| 1:00 – 2:30 | Q1 — C'est quoi ? | Panda3D en une phrase, licence, positionnement |
| 2:30 – 5:00 | Démo | Scène, animation, 500 cubes, jour/nuit, fil de fer |
| 5:00 – 7:30 | Q2 — Ce qui a fonctionné | Installation, API Python, performance, outils |
| 7:30 – 10:30 | Q3 — Ce qui a bloqué | Ombres, PBR, absence d'éditeur, pipeline d'assets |
| 10:30 – 12:30 | Q4 — Pour quel contexte ? | Recommandations et contre-indications |
| 12:30 – 14:00 | Q5 — Avis | Note 3,5/5 et justification |
| 14:00 – 15:00 | Questions | — |

---

## Q1 — C'est quoi ?

> Panda3D est un moteur 3D open source en C++ avec une API Python, gratuit
> (licence BSD-3-Clause), utilisé pour des jeux, des simulations et de
> l'enseignement.

À dire :

- développé à l'origine par Disney VR Studio, maintenu par Carnegie Mellon ;
- version stable 1.10.16 (décembre 2025) ;
- installable avec `pip install panda3d` ;
- pas un « Unity open source » : c'est une bibliothèque 3D, pas un studio clé
  en main.

---

## Q2 — Ce qui a fonctionné

À montrer pendant la démo :

1. **Installation** : un wheel, aucune compilation, prêt en une commande.
2. **Scène** : chargement de modèles fournis, textures, brouillard, éclairage.
3. **Animation** : `Actor` + `loop("walk")` sur le panda.
4. **500 cubes** : touche `C`, ~156 FPS, HUD en direct.
5. **Jour/nuit** : touche `L` ; **fil de fer** : `F3`.
6. **Outils** : `pstats` et `pview` cités, captures automatiques.

Message clé : pour prototyper en Python, on obtient un résultat visible très
vite, sans assets externes.

---

## Q3 — Ce qui a bloqué

1. **Ombres dynamiques** : ça marche, mais il faut régler le frustum de la
   lumière. Un sol plat double-face donne de l'acné d'ombre ; le test isolé
   `test_ombres.py` montre une ombre propre sur un sol volumique.
2. **PBR** : pas natif. `panda3d-simplepbr` s'installe et s'active, mais le
   rendu est surexposé sans calibration des matériaux et de l'exposition.
3. **Pas d'éditeur de scène / matériaux / animation** : tout se fait en code ou
   dans Blender, avec `blend2bam` ou glTF.
4. **Pipeline d'assets artisanal** : pas de « glisser-déposer », peu de plugins.
5. **Plateformes** : desktop solide, mobile / console / Web absents ou
   expérimentaux.

---

## Q4 — Pour quel contexte ?

**Recommander pour :**

- enseignement, cours de 3D et de programmation graphique ;
- prototypage rapide en Python, outils internes, preuves de concept ;
- simulations scientifiques et visualisations interactives desktop ;
- jeux stylisés de petite / moyenne taille avec une équipe Python ;
- projets où le coût et la licence sont contraignants.

**Ne pas recommander pour :**

- AAA photoréaliste, ray tracing, GI ;
- mobile, console ou Web comme cible principale ;
- équipe d'artistes travaillant dans un éditeur visuel ;
- projet dépendant d'un Asset Store ou de nombreux plugins.

---

## Q5 — Avis préliminaire

> **3,5 / 5** — Excellent moteur de prototypage et d'enseignement en Python,
> rapide et libre, mais freiné par l'absence d'éditeur, un pipeline d'assets
> artisanal et un rendu moderne qui demande des extensions.

Justification en une phrase :

- **+** licence BSD, API Python simple, performance desktop, documentation ;
- **−** pas d'éditeur, PBR/ombres à régler, plateformes limitées, écosystème
  réduit.

---

## Déroulé de la démo

```powershell
cd TP03/Recherche_tests/code
.venv\Scripts\activate
python main.py
```

Commandes à montrer :

| Touche | Effet |
|---|---|
| Flèches / ZQSD | orbiter la caméra |
| Molette | zoom |
| `C` | ajouter / retirer 500 cubes |
| `L` | jour / nuit |
| `F3` | fil de fer |
| `F12` | capture d'écran |
| `Échap` | quitter |

Plan B si la démo ne démarre pas : ouvrir les captures dans
`Recherche_tests/captures/` (01 à 05) et commenter.

---

## Diapositives suggérées (6)

1. **Titre** — Panda3D, TP03, Alix VIGNY.
2. **C'est quoi ?** — définition, licence, version, positionnement.
3. **Démo** — capture `01-scene.png` + `02-500-cubes.png`.
4. **Ce qui a fonctionné** — installation, API, performance (chiffres).
5. **Ce qui a bloqué** — ombres (`05-ombres.png`), PBR, éditeur absent.
6. **Verdict** — contexte recommandé + note 3,5/5.

---

## Chiffres à retenir

- Scène de base : **~1 248 FPS** (0,80 ms/frame).
- 500 cubes animés : **~156 FPS** (6,41 ms/frame).
- Coût des 500 objets : **~5,6 ms/frame**, surtout des draw calls.
- Licence : **BSD-3-Clause**, usage commercial gratuit, sans redevance.
- Dernière version stable : **1.10.16**, 25 décembre 2025.
