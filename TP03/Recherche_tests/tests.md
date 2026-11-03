# TP03 — Recherche et tests : Panda3D

**Étudiant :** Alix VIGNY  
**Cours :** 420-5SH-AA — Veille et intégration technologique  
**Technologie évaluée :** Panda3D 1.10.16

Ce document consigne l'installation, les scénarios testés, les résultats mesurés et
les limites observées. L'analyse est dans [`../Analyse.md`](../Analyse.md).

---

## 1. Objectif des tests

Vérifier concrètement, avec un petit projet exécutable, que Panda3D :

- s'installe rapidement sur Windows avec Python ;
- charge des modèles, des textures et une animation squelettique ;
- gère éclairage, ombres, brouillard, transparence et changements d'état ;
- tient une scène de 500 objets animés avec un framerate confortable ;
- expose des outils de diagnostic (HUD, captures, profilage).

Le code complet est dans [`code/`](./code/) et les captures dans
[`captures/`](./captures/).

---

## 2. Environnement de test

| Élément | Valeur |
|---|---|
| Système | Windows 11 Professionnel 10.0.26200, 64 bits |
| Processeur | Intel Core i7-13620H |
| Mémoire | 16 Go |
| GPU | NVIDIA GeForce RTX 4050 Laptop GPU |
| Python | 3.14.5 |
| Panda3D | 1.10.16 (wheel `cp314-win_amd64`) |
| PBR | `panda3d-simplepbr` 0.13.1 |
| Résolution | 1280 × 720 |
| VSync | désactivée uniquement pendant le benchmark |

Panda3D 1.10.16 est le dernier stable officiel (publié le 25 décembre 2025).
Le wheel Windows pour Python 3.14 existe : l'installation ne demande aucune
compilation.

---

## 3. Installation

```powershell
cd TP03/Recherche_tests/code
python -m venv .venv
.venv\Scripts\activate
pip install -r requirements.txt
```

Sous macOS / Linux :

```bash
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
```

`requirements.txt` contient `panda3d==1.10.16` et `panda3d-simplepbr==0.13.1`.
Le dossier `.venv/` et les captures générées ne sont pas versionnés.

---

## 4. Scénarios testés

| # | Test | Commande / action | Résultat attendu | Résultat observé |
|---|---|---|---|---|
| T01 | Démarrage de la démo | `python main.py` | Fenêtre 1280×720, scène animée | OK |
| T02 | Captures automatiques | `python main.py --shot` | 4 PNG générés puis fermeture | OK |
| T03 | Animation `Actor` | observer le panda | Animation `walk` en boucle | OK |
| T04 | Charge de 500 objets | touche `C` | 500 cubes animés | OK, ~156 FPS en moyenne |
| T05 | Cycle jour / nuit | touche `L` | Fond, brouillard et lumières changent | OK |
| T06 | Mode fil de fer | touche `F3` | Scène en wireframe | OK |
| T07 | Ombres dynamiques | `python test_ombres.py` | Ombre portée nette | OK après réglage du sol |
| T08 | Rendu PBR | `python main.py --pbr` | Matériaux PBR | OK techniquement, rendu surexposé sans réglage |
| T09 | Benchmark | `python main.py --benchmark` | FPS et temps par frame | OK, voir §5 |
| T10 | Stabilité | relancer chaque mode 3 fois | Aucun crash | OK |

### Détail des tests marquants

**T03 — Animation.** `Actor` charge `models/panda-model` et l'animation
`models/panda-walk4`, puis `loop("walk")` boucle l'animation. C'est l'API
habituelle de Panda3D : pas de graphe d'état ni de blend tree, mais suffisant
pour du prototypage.

**T04 — 500 objets.** Les cubes sont des copies d'un même modèle, animés
individuellement par une tâche (`taskMgr`). Chaque copie reste un `NodePath`
distinct : 500 draw calls environ. C'est volontaire, pour mesurer le coût réel
d'une scène naïve.

**T07 — Ombres.** Le shadow mapping fonctionne (`setShadowCaster`,
`setShaderAuto`, réglage du frustum de la lumière). En revanche, un sol plat
« carte » rendu double-face produit de l'acné d'ombre (moiré). Le test isolé
utilise un sol volumique (boîte aplatie) et donne une ombre propre. C'est une
limite de réglage, pas une absence de fonctionnalité.

**T08 — PBR.** `panda3d-simplepbr` s'installe par pip et s'active en une ligne
(`simplepbr.init(enable_shadows=True)`). Sur les modèles fournis, sans matériaux
PBR ni réglage d'exposition, le résultat est surexposé. Nous avons donc gardé le
rendu standard pour les captures finales.

---

## 5. Benchmark

### Protocole

- 1280 × 720, VSync désactivée, audio désactivé ;
- 300 frames mesurées, les 5 premières ignorées (échauffement) → 295 valeurs ;
- 3 répétitions par scénario, sur la même machine ;
- scénario A : scène de base + 500 cubes animés ;
- scénario B : scène de base sans cubes (`--no-cubes`).

Commande :

```powershell
python main.py --benchmark
python main.py --benchmark --no-cubes
```

Journal brut : [`benchmark-log.txt`](./benchmark-log.txt).

### Résultats

| Scénario | Rép. | FPS moyen | Temps moyen | p99 |
|---|---:|---:|---:|---:|
| 500 cubes | 1 | 153,4 | 6,52 ms | 7,64 ms |
| 500 cubes | 2 | 164,6 | 6,07 ms | 7,29 ms |
| 500 cubes | 3 | 150,3 | 6,65 ms | 8,35 ms |
| **Moyenne** | | **156,1** | **6,41 ms** | — |
| Sans cubes | 1 | 1239,4 | 0,81 ms | 1,39 ms |
| Sans cubes | 2 | 1214,6 | 0,82 ms | 1,35 ms |
| Sans cubes | 3 | 1291,6 | 0,77 ms | 1,26 ms |
| **Moyenne** | | **1248,5** | **0,80 ms** | — |

### Interprétation

- La scène de base tourne à ~1 250 FPS : le moteur et le rendu de quelques
  objets ne sont pas un facteur limitant sur ce GPU.
- Les 500 cubes coûtent ~5,6 ms par frame, soit ~156 FPS. Le GPU n'est pas
  saturé : le coût vient surtout du nombre de nœuds et de draw calls, pas du
  remplissage de pixels.
- Panda3D ne fusionne pas automatiquement les objets. Pour une scène réelle, il
  faudrait regrouper la géométrie (`flattenStrong`, `InstancedNode`, geom
  merging) ou utiliser l'instanciation.
- Le p99 reste proche de la moyenne : pas de pic de stabilité majeur sur 295
  frames.

---

## 6. Ce qui a bien fonctionné

- Installation pip immédiate, wheel binaire, aucune compilation.
- API Python cohérente : charger un modèle, le placer, l'éclairer et l'animer
  tient en quelques lignes.
- Modèles et textures d'exemple fournis avec le moteur : un échantillon
  fonctionne sans assets externes.
- `Actor`, `taskMgr`, `DirectGUI`, `pstats`, `pview` : boîte à outils complète
  pour prototyper et diagnostiquer.
- Rendu stable, aucune fuite ni crash sur les relances.

## 7. Ce qui a bloqué ou demandé du travail

- **Aucun éditeur de scène officiel.** Tout se fait en code ou via Blender +
  `blend2bam` / glTF. Pour une équipe habituée à Unity ou Godot, le choc est
  réel.
- **Ombres capricieuses.** Le shadow mapping demande de régler le frustum de la
  lumière et d'éviter les grandes surfaces double-face. L'acné d'ombre est
  visible dès qu'on sort des exemples officiels.
- **PBR non natif.** Il faut une extension communautaire, et le rendu doit être
  calibré (exposition, matériaux, environnement).
- **Pipeline d'assets artisanal.** Pas d'importeur universel « glisser-déposer »
  ni de matériaux intégrés : on dépend d'outils externes.
- **Documentation parfois datée.** Le manuel est riche, mais certains exemples
  sentent la version 1.9, et les réponses de forum sont parfois anciennes.

---

## 8. Fichiers livrés

```
TP03/Recherche_tests/
├── tests.md
├── benchmark-log.txt
├── captures/
│   ├── 01-scene.png
│   ├── 02-500-cubes.png
│   ├── 03-nuit.png
│   ├── 04-fil-de-fer.png
│   └── 05-ombres.png
└── code/
    ├── main.py
    ├── test_ombres.py
    ├── requirements.txt
    └── .gitignore
```

`main.py` accepte `--shot`, `--benchmark`, `--no-cubes` et `--pbr`.
`test_ombres.py` isole le test de shadow mapping.
