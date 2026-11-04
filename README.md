<div align="center">

# Solveur de Kepler

### Mécanique orbitale · Python · Orbites elliptiques

Calcule l’anomalie excentrique à partir de l’anomalie moyenne et de l’excentricité.

![Python 3.10+](https://img.shields.io/badge/Python-3.10%2B-3776AB?logo=python&logoColor=white)
![Sans dépendance](https://img.shields.io/badge/dépendances-aucune-2E8B57)
![Orbites elliptiques](https://img.shields.io/badge/orbites-elliptiques-5865F2)

</div>

---

## Le projet

Le solveur détermine l’anomalie excentrique $E$ à partir de l’anomalie moyenne $M$ et de l’excentricité $e$, par la méthode de Newton. Les angles sont affichés en radians et en degrés.

## Utilisation

Python 3.10 ou plus récent est nécessaire. Lance le programme depuis le dossier du projet :

\`\`\`bash
python kepler.py
\`\`\`

Saisis l’anomalie moyenne en degrés et une excentricité comprise entre $0$ inclus et $1$ exclu.

## Équation

$$
M = E - e\sin(E)
$$

Les calculs sont réalisés en radians. Le programme normalise la solution dans l’intervalle $[0, 2\pi)$.

## Hypothèses et limites

Le solveur couvre les orbites elliptiques uniquement. Les orbites paraboliques et hyperboliques demandent des formulations différentes. La méthode de Newton s’arrête lorsque la correction devient inférieure à la tolérance définie dans le programme.

## Fichiers

[\`kepler.py\`](kepler.py) contient le solveur numérique et l’interface en ligne de commande.

---

<div align="center">

Projet personnel d’apprentissage en mécanique orbitale et programmation.

</div>