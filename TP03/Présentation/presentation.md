# TP03 - Présentation de Panda3D

---

## Q1 - C'est quoi ?

> Panda3D est un moteur 3D open source en C++ avec une API Python, gratuit
> (licence BSD-3-Clause), utilisé pour des jeux, des simulations et de
> l'enseignement.

- Développé à l'origine par Disney VR Studio, maintenu par Carnegie Mellon University ;
- Version stable 1.10.16 (décembre 2025) ;
- Installable avec `pip install panda3d` ;
- Pas un "Unity open source" : c'est une bibliothèque 3D avant tout.

---

## Q2 - Ce qui a fonctionné

1. **Installation** : Via pip, aucune compilation, prêt en une commande.
2. **Scène** : chargement de modèles fournis, textures, brouillard, éclairage.
3. **Animation** : `Actor` + `loop("walk")` sur le panda.
4. **5000 cubes** : touche `C`, ~54 FPS, HUD en direct.
5. **Jour/nuit** : touche `L`.
6. **fil de fer** : `F3`.
7. **Outils** : `pstats` et `pview` (informations et capture d'écrans).

- Pour prototyper en Python, on obtient un résultat visible très
vite, sans assets externes.

---

## Q3 - Ce qui a bloqué

1. **Ombres dynamiques** : ça marche, mais il faut régler le frustum de la
   lumière. Un sol plat double-face donne de l'acné d'ombre
2. **PBR** : pas natif. `panda3d-simplepbr` s'installe et s'active, mais le
   rendu est surexposé sans calibration des matériaux et de l'exposition.
3. **Pas d'éditeur de scène / matériaux / animation** : tout se fait en code ou
   dans Blender, avec `blend2bam`.
4. **Pipeline d'assets artisanal** : pas de "glisser-déposer", peu de plugins.
5. **Plateformes** : desktop solide, mobile / console / Web absents ou
   expérimentaux.

---

## Q4 - Pour quel contexte ?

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

## Q5 - Avis préliminaire

> **3,5 / 5** - Excellent moteur de prototypage et d'enseignement en Python,
> rapide et libre, mais freiné par l'absence d'éditeur, un pipeline d'assets
> artisanal et un rendu moderne qui demande des extensions.

- **+** licence BSD, API Python simple, performance desktop, documentation ;
- **−** pas d'éditeur, PBR/ombres à régler, plateformes limitées, écosystème
  réduit.

---

## Test

```powershell
cd TP03/Recherche_tests/code
.venv\Scripts\activate
python main.py
```

| Touche | Effet |
|---|---|
| Flèches / ZQSD | orbiter la caméra |
| Molette | zoom |
| `C` | ajouter / retirer 5000 cubes |
| `L` | jour / nuit |
| `F3` | fil de fer |
| `F12` | capture d'écran |
| `Échap` | quitter |

![1](../Recherche_tests/captures/01-scene.png)
![2](../Recherche_tests/captures/02-5000-cubes.png)
![3](../Recherche_tests/captures/03-nuit.png)
![4](../Recherche_tests/captures/04-fil-de-fer.png)
![5](../Recherche_tests/captures/05-ombres.png)