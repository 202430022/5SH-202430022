# TP03 - Analyse de Panda3D

## Résumé

Panda3D est un moteur 3D open source en C++ avec une API Python sous licence BSD-3-Clause. La scène de base tourne à ~1 248 FPS et la scène à 5000 cubes à ~54 FPS. Il n'y a pas d'éditeur de scène. Le PBR et les ombres demandent des extensions.

**Note globale : 3,5 / 5.**

## Méthode

Tests sur Windows 11, Python 3.14.5 et Panda3D 1.10.16.

| Scénario | Résultat |
|---|---|
| Scène de base, 1280x720, VSync off | ~1 248 FPS (0,80 ms) |
| Scène + 5000 cubes animés | ~54 FPS (18.00 ms) |
| Stabilité | Aucun crash |

## Évaluation

### 1. Licence et coût - 5 / 5
Licence BSD-3-Clause, copyright Carnegie Mellon. Usage commercial gratuit et sans redevance.

### 2. Courbe d'apprentissage - 3,5 / 5
API Python simple, mais moteur bas niveau sans éditeur. Il faut tout coder.

### 3. Documentation et communauté - 4 / 5
Manuel complet, exemples nombreux et forum actif. GitHub compte ~5 200 étoiles.

### 4. Langages - 3 / 5
Cœur en C++, API Python complète. Pas de support officiel pour d'autres langages.

### 5. Rendu graphique - 3 / 5
Éclairage, ombres et brouillard de base. PBR via une extension (`simplepbr`). Pas de ray tracing.

### 6. Performance - 3,5 / 5
Très rapide (~1 248 FPS). Le coût des 5000 cubes vient des draw calls à optimiser manuellement.

### 7. Plateformes - 2,5 / 5
Windows, macOS et Linux seulement. Pas de mobile, console ou Web.

### 8. Outils - 2,5 / 5
Outils de debug utiles (`pstats`, `pview`), mais aucun éditeur visuel.

### 9. Écosystème - 2,5 / 5
Quelques extensions utiles (`simplepbr`, `gltf`), mais un écosystème globalement restreint.

### 10. Pérennité - 4 / 5
Projet mature et stable avec des versions régulières. L'équipe reste petite.

## Synthèse

| Critère | Note |
|---|---:|
| Licence et coût | 5,0 / 5 |
| Courbe d'apprentissage | 3,5 / 5 |
| Documentation et communauté | 4,0 / 5 |
| Langages | 3,0 / 5 |
| Rendu graphique | 3,0 / 5 |
| Performance | 3,5 / 5 |
| Plateformes | 2,5 / 5 |
| Outils | 2,5 / 5 |
| Écosystème | 2,5 / 5 |
| Pérennité | 4,0 / 5 |
| **Note globale** | **3,5 / 5** |

**Forces**
- Gratuit et permissif.
- API Python simple.
- Performances élevées sur desktop.
- Projet actif.

**Limites**
- Pas d'éditeur de scène.
- PBR et ombres à configurer.
- Pas de support mobile ou Web.
- Écosystème réduit.

## Recommandation

**Pour :**
- L'apprentissage de la 3D.
- Le prototypage en Python.
- Les projets desktop simples.

**Pas pour :**
- Un jeu AAA photoréaliste.
- Le mobile ou le Web.
- Une équipe sans codeurs.

## Sources

- Site officiel : https://www.panda3d.org/
- Documentation : https://docs.panda3d.org/
- GitHub : https://github.com/panda3d/panda3d