# TP03 - Recherche et tests : Panda3D

**Étudiant :** Alix VIGNY  
**Cours :** 420-5SH-AA - Veille et intégration technologique  
**Technologie :** Panda3D 1.10.16

## Environnement

| Élément | Valeur |
|---|---|
| Système | Windows 11, 64 bits |
| Processeur | Intel Core i7-13620H |
| Mémoire | 16 Go |
| GPU | NVIDIA RTX 4050 |
| Python / Panda3D | 3.14.5 / 1.10.16 |
| Résolution / VSync | 1280x720 / Désactivée |

## Installation

```powershell
cd TP03/Recherche_tests/code
python -m venv .venv
.venv\Scripts\activate
pip install -r requirements.txt
```

## Tests

| # | Test | Action | Résultat |
|---|---|---|---|
| T01 | Démarrage | `python main.py` | OK |
| T02 | Captures | `python main.py --shot` | OK |
| T03 | Animation | Observer le panda | OK |
| T04 | 500 objets | Touche `C` | OK (~156 FPS) |
| T05 | Jour / nuit | Touche `L` | OK |
| T06 | Fil de fer | Touche `F3` | OK |
| T07 | Ombres | `python test_ombres.py` | OK |
| T08 | PBR | `python main.py --pbr` | OK (surexposé) |
| T09 | Benchmark | `python main.py --benchmark` | OK |
| T10 | Stabilité | Relancer chaque mode | Aucun crash |

## Benchmark

| Scénario | Rép. | FPS | Temps |
|---|---:|---:|---:|
| 500 cubes | 1 | 153,4 | 6,52 ms |
| 500 cubes | 2 | 164,6 | 6,07 ms |
| 500 cubes | 3 | 150,3 | 6,65 ms |
| **Moyenne** | | **156,1** | **6,41 ms** |
| Sans cubes | 1 | 1239,4 | 0,81 ms |
| Sans cubes | 2 | 1214,6 | 0,82 ms |
| Sans cubes | 3 | 1291,6 | 0,77 ms |
| **Moyenne** | | **1248,5** | **0,80 ms** |

## Bilan

**Points forts :**
- Installation simple via pip.
- API Python claire.
- Outils de debug inclus (`pstats`).

**Points bloquants :**
- Pas d'éditeur officiel.
- Configuration manuelle des ombres et du PBR.

## Fichiers

```
TP03/Recherche_tests/
├── tests.md
├── benchmark-log.txt
├── captures/
└── code/
    ├── main.py
    ├── test_ombres.py
    └── requirements.txt
```