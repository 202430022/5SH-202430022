# TP03 — Analyse : Panda3D

**Étudiant :** Alix VIGNY  
**Cours :** 420-5SH-AA — Veille et intégration technologique  
**Collège d'Alma**  
**Technologie :** Panda3D 1.10.16  
**Date :** novembre 2026

---

## 1. Résumé exécutif

Panda3D est un moteur de jeu et de rendu 3D open source développé en C++ avec
une API Python de premier plan. Il est maintenu depuis plus de vingt ans et
distribué sous licence BSD-3-Clause, ce qui autorise gratuitement l'usage
commercial, la modification et la redistribution.

Je l'ai testé avec un petit projet exécutable : scène 3D, animation squelettique,
éclairage, ombres, brouillard, cycle jour/nuit, mode fil de fer, 500 objets
animés et benchmark. Le moteur s'installe en une commande, tourne à plus de
1 200 FPS sur une scène simple et encaisse 500 objets à ~156 FPS. En revanche,
il n'offre pas d'éditeur de scène officiel, son pipeline d'assets repose sur des
outils externes et son rendu moderne (PBR, ombres) demande des extensions et du
réglage.

**Note globale : 3,5 / 5.** Excellent outil de prototypage, d'enseignement et de
simulation en Python ; peu adapté à une production AAA, au mobile ou au Web.

---

## 2. Méthodologie

Les tests ont été réalisés sur Windows 11 avec Python 3.14.5 et Panda3D 1.10.16
(wheel officiel). Le projet `Recherche_tests/code/main.py` sert de banc d'essai :
il charge des modèles fournis avec le moteur, anime un panda, éclaire la scène,
ajoute 500 cubes, bascule jour/nuit et fil de fer, puis mesure les performances.
Un second script (`test_ombres.py`) isole le shadow mapping.

Le détail des commandes, des scénarios et des résultats bruts se trouve dans
[`Recherche_tests/tests.md`](./Recherche_tests/tests.md) et
[`Recherche_tests/benchmark-log.txt`](./Recherche_tests/benchmark-log.txt).
Les captures sont dans [`Recherche_tests/captures/`](./Recherche_tests/captures/).

| Scénario | Résultat mesuré |
|---|---|
| Scène de base, 1280×720, VSync off | ~1 248 FPS (0,80 ms/frame) |
| Scène + 500 cubes animés | ~156 FPS (6,41 ms/frame) |
| Coût des 500 objets | ~5,6 ms/frame, surtout des draw calls |
| Stabilité | aucun crash sur les relances |

---

## 3. Évaluation par critère

### 3.1. Licence et coût — 5 / 5

Panda3D est distribué sous **BSD-3-Clause**, copyright Carnegie Mellon
University. La licence autorise l'usage commercial, la modification, la
redistribution et l'embarquement dans un produit fermé, sans redevance. Le code
source complet est sur GitHub.

C'est le point le plus fort du moteur : aucun coût, aucune restriction
d'usage commercial, aucun risque de changement de licence. Pour une PME ou un
étudiant, c'est plus simple qu'Unity ou Unreal, dont les grilles tarifaires
évoluent.

### 3.2. Courbe d'apprentissage — 3,5 / 5

L'API Python est directe : quelques lignes suffisent pour ouvrir une fenêtre,
charger un modèle et l'animer. Le modèle mental (graphe de scène, `NodePath`,
tâches) est classique et bien documenté.

Mais Panda3D reste un moteur « bas niveau » : pas d'éditeur visuel, pas de
système de scènes cliquable, pas de matériaux intégrés. Il faut comprendre la
caméra, les lumières, les shaders et le pipeline d'assets. Un débutant en 3D
sera plus vite productif dans Godot ; un développeur Python à l'aise avec la 3D
s'y retrouvera vite.

### 3.3. Documentation et communauté — 4 / 5

Le manuel officiel (`docs.panda3d.org`) est complet : installation, tutoriel
« Hello World », graphe de scène, éclairage, ombres, physique, audio,
déploiement. Les exemples fournis avec le SDK sont nombreux et exécutables.

La communauté est plus petite que celle d'Unity ou Godot, mais active : forum
Discourse, GitHub avec ~5 200 étoiles, ~900 forks et ~380 issues ouvertes
(chiffres consultés en novembre 2026). Le dépôt a reçu des commits jusqu'en
juillet 2026. Les réponses de forum sont parfois anciennes et certains exemples
datent de la version 1.9, ce qui demande un peu de discernement.

### 3.4. Langages de programmation — 3 / 5

Le cœur est en **C++**, avec une **API Python** très complète et une API C++.
Pour une équipe Python, c'est excellent : pas de langage de script propriétaire,
pas de wrapper à maintenir.

En revanche, il n'y a pas de support officiel de C#, JavaScript/TypeScript, Rust
ou GDScript. Une équipe Unity (C#) ou Godot (GDScript) doit changer de langage.
Le C++ reste possible mais plus lourd à mettre en place que le Python.

### 3.5. Qualité du rendu graphique — 3 / 5

Le rendu est un moteur forward classique : éclairage par sommets/pixels,
lumières directionnelles, ponctuelles et spot, brouillard, transparence,
ombres dynamiques par shadow mapping. Le rendu stylisé est propre et rapide.

Les limites sont claires :

- **PBR non natif** : il faut `panda3d-simplepbr` (extension communautaire) et
  calibrer l'exposition et les matériaux. Notre essai `--pbr` s'affiche, mais
  surexposé sans réglage.
- **Ombres** : le shadow mapping fonctionne, mais demande de régler le frustum
  de la lumière. Un sol plat double-face produit de l'acné d'ombre ; un sol
  volumique donne une ombre nette (voir `05-ombres.png`).
- **Pas de ray tracing**, pas de GI temps réel, pas de post-traitement intégré
  équivalent à Unreal ou Unity HDRP.

Pour un jeu stylisé, une visualisation scientifique ou une simulation, c'est
largement suffisant. Pour du photoréalisme, non.

### 3.6. Performance et optimisation — 3,5 / 5

Sur ma machine (RTX 4050 Laptop), la scène de base tourne à ~1 248 FPS et la
scène avec 500 cubes animés à ~156 FPS. Le moteur est donc très rapide quand la
scène reste simple.

Le point négatif est l'absence de fusion automatique : 500 `NodePath` distincts
coûtent ~5,6 ms/frame, principalement en draw calls et en gestion de nœuds. Il
faut optimiser à la main (`flattenStrong`, instanciation, regroupement de
géométrie). Panda3D fournit `pstats`, un profiler graphique intégré, ce qui aide
beaucoup pour identifier le goulot d'étranglement.

La stabilité est bonne : aucun crash, aucun pic de frame majeur (p99 proche de
la moyenne) sur 295 frames par répétition.

### 3.7. Plateformes cibles — 2,5 / 5

Le SDK officiel 1.10.16 propose des installateurs **Windows**, **macOS** et
**Linux/Ubuntu**. Le moteur est historiquement solide sur desktop.

En revanche, il n'y a pas de support officiel clé en main pour **mobile**,
**consoles** ou **Web** dans cette version. Le déploiement desktop existe
(`deploy-ng`), mais publier sur Steam, console ou navigateur demande des
bricolages ou des modules externes. C'est un frein majeur pour un studio qui
vise plusieurs plateformes.

### 3.8. Outils intégrés — 2,5 / 5

Panda3D fournit une boîte à outils utile :

- `pstats` : profiler de frames et de ressources ;
- `pview` : visionneuse de modèles ;
- `DirectGUI` : interface graphique intégrée ;
- Bullet : physique 3D ;
- Assimp : import de formats 3D ;
- OpenAL / FMOD : audio ;
- outils de déploiement.

Mais il manque l'essentiel d'un moteur moderne « tout-en-un » : **pas d'éditeur
de scènes officiel**, pas d'éditeur de matériaux, pas d'éditeur d'animation, pas
de terrain, pas de système de particules visuel. Le travail se fait en code, et
les assets passent par Blender + `blend2bam` ou glTF. C'est cohérent avec la
philosophie « bibliothèque avant tout », mais coûteux en production.

### 3.9. Écosystème et extensions — 2,5 / 5

L'écosystème pip est réel : `panda3d-simplepbr` pour le PBR, `panda3d-gltf` pour
glTF, `panda3d-blend2bam` pour Blender. Ces paquets sont maintenus et
s'installent sans compilation.

Cela reste modeste comparé à Unity Asset Store, Unreal Marketplace ou Godot
Asset Library : peu de plugins, peu d'assets prêts à l'emploi, peu de tutoriels
récents en français. Il faut souvent écrire soi-même ce que d'autres moteurs
fournissent.

### 3.10. Pérennité du projet — 4 / 5

Panda3D existe depuis le début des années 2000, issu des travaux de Disney VR
Studio, puis maintenu par Carnegie Mellon University et une communauté de
contributeurs. Le dépôt GitHub est actif, les versions sortent à un rythme
annuel (1.10.14 en janvier 2024, 1.10.15 en novembre 2024, 1.10.16 en décembre
2025), et le projet n'est pas archivé.

La faiblesse est la taille de l'équipe et du marché : pas de géant industriel
derrière, une communauté niche, une feuille de route moins visible que celle
d'Unreal ou Unity. Le risque de disparition brutale est faible, mais le risque
de stagnation ou de retard technologique est réel.

---

## 4. Synthèse

| Critère | Note |
|---|---:|
| Licence et coût | 5,0 / 5 |
| Courbe d'apprentissage | 3,5 / 5 |
| Documentation et communauté | 4,0 / 5 |
| Langages de programmation | 3,0 / 5 |
| Qualité du rendu graphique | 3,0 / 5 |
| Performance et optimisation | 3,5 / 5 |
| Plateformes cibles | 2,5 / 5 |
| Outils intégrés | 2,5 / 5 |
| Écosystème et extensions | 2,5 / 5 |
| Pérennité du projet | 4,0 / 5 |
| **Note globale** | **3,5 / 5** |

### Forces

- Licence BSD-3-Clause, gratuite et sans redevance.
- API Python simple, idéale pour prototyper et enseigner.
- Moteur rapide sur desktop, stable, avec profiler intégré.
- Documentation officielle riche et exemples fournis.
- Projet ancien, actif et maintenu.

### Limites

- Pas d'éditeur de scène, de matériaux ou d'animation officiel.
- Pipeline d'assets dépendant de Blender et d'extensions.
- PBR, ombres et rendu moderne à régler soi-même.
- Support mobile, console et Web absent ou expérimental.
- Écosystème et communauté plus petits que Unity, Unreal ou Godot.

---

## 5. Recommandation par contexte

**Je recommande Panda3D pour :**

- l'enseignement et les cours de 3D / programmation graphique ;
- le prototypage rapide en Python (outil interne, démo, preuve de concept) ;
- les simulations scientifiques, visualisations de données et applications
  interactives desktop ;
- les jeux stylisés de petite ou moyenne envergure, portés par une équipe à
  l'aise avec Python ;
- les projets où la licence et le coût sont des contraintes fortes.

**Je ne le recommande pas pour :**

- un jeu AAA photoréaliste ou un projet nécessitant ray tracing et GI ;
- un jeu mobile, console ou Web comme cible principale ;
- une équipe d'artistes qui travaille principalement dans un éditeur visuel ;
- un projet qui dépend d'un Asset Store, de plugins nombreux ou d'un pipeline
  « glisser-déposer » ;
- une équipe C#/Unity qui ne veut pas changer de langage.

---

## 6. Avis final

Panda3D est un moteur sérieux, stable et généreux, mais ce n'est pas un
« Unity open source ». C'est une bibliothèque 3D complète pour développeurs :
elle donne le contrôle et la liberté, au prix d'un éditeur absent et d'un
pipeline à construire. Pour apprendre la 3D, prototyper en Python ou livrer une
application desktop sur mesure, c'est un excellent choix. Pour produire un jeu
commercial multiplateforme avec une équipe d'artistes, d'autres moteurs sont
plus adaptés.

**Note : 3,5 / 5.**

---

## 7. Sources

Consultées le 3 novembre 2026 :

- Site officiel Panda3D — <https://www.panda3d.org/>
- Page des fonctionnalités — <https://www.panda3d.org/features/>
- Téléchargement du SDK 1.10.16 — <https://www.panda3d.org/download/sdk-1-10-16/>
- Manuel officiel — <https://docs.panda3d.org/1.10/python/index>
- Guide de l'éclairage — <https://docs.panda3d.org/1.10/python/programming/render-attributes/lighting>
- Dépôt GitHub — <https://github.com/panda3d/panda3d>
- Licence BSD-3-Clause — <https://github.com/panda3d/panda3d/blob/master/LICENSE>
- PyPI `panda3d` — <https://pypi.org/project/panda3d/>
- `panda3d-simplepbr` — <https://github.com/Moguri/panda3d-simplepbr>
- `panda3d-gltf` — <https://github.com/Moguri/panda3d-gltf>
- `blend2bam` — <https://github.com/Moguri/blend2bam>

---

## 8. Usage de l'IA générative

Un assistant IA (OpenCode) a été utilisé pour :

- structurer ce document et le plan de présentation ;
- aider à écrire et déboguer le code de démonstration ;
- vérifier certaines informations factuelles (licence, versions, plateformes)
  à partir des sources officielles ci-dessus.

Les tests ont été exécutés sur ma machine, les résultats du benchmark sont
issus de mes propres exécutions, et l'analyse / la note finale sont les miennes.
