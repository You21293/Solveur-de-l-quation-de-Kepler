<div align="center">

# Solveur de Kepler

### Mécanique orbitale · Python · Orbites elliptiques

Calcule l'anomalie excentrique à partir de l'anomalie moyenne et de l'excentricité.

![Python 3.10+](https://img.shields.io/badge/Python-3.10%2B-3776AB?logo=python&logoColor=white)
![Sans dépendance](https://img.shields.io/badge/dépendances-aucune-2E8B57)
![Orbites elliptiques](https://img.shields.io/badge/orbites-elliptiques-5865F2)

</div>

---

## Fonctionnement

Le solveur détermine l'anomalie excentrique $E$ à partir de l'anomalie moyenne $M$ et de l'excentricité $e$, par la méthode de Newton. Les angles sont affichés en radians et en degrés. Le calcul s'arrête lorsque la correction est inférieure à la tolérance définie dans le programme.

## Utilisation

Python 3.10 ou plus récent est nécessaire. Depuis le dossier du projet :

```bash
python kepler.py
```

Saisis l'anomalie moyenne en degrés et une excentricité comprise entre $0$ inclus et $1$ exclu.

## Équation et domaine

```
M = E - e sin(E)
```

Les calculs sont réalisés en radians. La solution affichée est normalisée dans l'intervalle $[0, 2π)$.

Le solveur couvre les orbites elliptiques uniquement; les orbites paraboliques et hyperboliques demandent d'autres formulations.

## Fichiers

- [`kepler.py`](kepler.py) : solveur numérique et interface en ligne de commande.
- L'image PNG du dépôt : exemple de données ou de résultat.

## Checklist

- [x] Valider l'excentricité, les nombres finis et la tolérance numérique.
- [x] Signaler l'échec si le solveur n'a pas convergé.
- [ ] Ajouter des tests automatisés pour les excentricités proches de 1.
