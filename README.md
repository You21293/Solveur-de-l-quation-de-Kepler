<div align="center">

# Solveur de Kepler

### Mécanique orbitale · Python · Visualisation interactive

Calcule l’anomalie excentrique d’une orbite elliptique et observe la position du satellite.

[**Ouvrir le visualiseur interactif ↗**](https://you21293.github.io/Solveur-de-l-quation-de-Kepler/)

![Python 3.10+](https://img.shields.io/badge/Python-3.10%2B-3776AB?logo=python&logoColor=white)
![Sans dépendance](https://img.shields.io/badge/dépendances-aucune-2E8B57)
![Orbites elliptiques](https://img.shields.io/badge/orbites-elliptiques-5865F2)

</div>

---

## Le projet

Le solveur détermine l’anomalie excentrique $E$ à partir de l’anomalie moyenne $M$ et de l’excentricité $e$. Le visualiseur web met à jour le résultat et la position sur l’ellipse pendant que tu ajustes les paramètres.

## Résultats

- Anomalie excentrique $E$ en degrés et en radians.
- Position du satellite sur l’ellipse.
- Résidu numérique pour suivre la précision de la solution.

## Utilisation

### Visualiseur web

Ouvre [le visualiseur interactif](https://you21293.github.io/Solveur-de-l-quation-de-Kepler/) dans un navigateur récent. Aucune installation n’est requise.

### Programme Python

Python 3.10 ou plus récent est nécessaire :

\`\`\`bash
python kepler.py
\`\`\`

Saisis l’anomalie moyenne en degrés et une excentricité comprise entre $0$ inclus et $1$ exclu.

## Équation

$$
M = E - e\sin(E)
$$

Le programme résout cette équation elliptique par la méthode de Newton. Les calculs sont réalisés en radians ; le programme accepte et affiche aussi les angles en degrés.

## Hypothèses et limites

Le solveur couvre les orbites elliptiques uniquement. Les orbites paraboliques et hyperboliques demandent des formulations différentes. La solution est normalisée dans l’intervalle $[0, 2\pi)$.

## Fichiers

| Fichier | Rôle |
|---|---|
| [\`index.html\`](index.html) | Visualiseur orbital interactif |
| [\`kepler.py\`](kepler.py) | Solveur numérique et interface en ligne de commande |

---

<div align="center">

Projet personnel d’apprentissage en mécanique orbitale et programmation.

</div>