<div align="center">

# Solveur de l’équation de Kepler

**Calculer l’anomalie excentrique à partir de l’anomalie moyenne et de l’excentricité.**

Un petit outil Python pour explorer les orbites elliptiques.

</div>

---

## Aperçu

Le programme résout numériquement l’équation de Kepler. Il demande l’anomalie moyenne $M$ en degrés et l’excentricité $e$, puis affiche l’anomalie excentrique $E$ en radians et en degrés.

## Équation résolue

$$
M = E - e \sin(E)
$$

La méthode de Newton améliore successivement une estimation de $E$ jusqu’à ce que le résidu soit suffisamment petit. Les angles sont manipulés en radians dans le calcul ; l’entrée et l’affichage utilisent des degrés pour faciliter l’utilisation.

## Prérequis

- Python 3.10 ou version ultérieure.
- Aucune bibliothèque externe.

## Lancer le programme

Depuis le dossier du projet :

\`\`\`bash
python kepler.py
\`\`\`

Sous Windows :

\`\`\`powershell
py kepler.py
\`\`\`

L’excentricité doit respecter $0 \leq e < 1$, ce qui correspond aux orbites elliptiques.

### Exemple

Pour une orbite circulaire ($e=0$), l’anomalie excentrique est égale à l’anomalie moyenne :

\`\`\`text
=== Solveur de l'équation de Kepler ===
Anomalie moyenne M (degrés) : 30
Excentricité e (0 ≤ e < 1) : 0

--- Résultat ---
Anomalie excentrique E : 0.5235987756 rad
Anomalie excentrique E : 30.00000000°
\`\`\`

## Structure

- \`kepler.py\` : solveur numérique et interface en ligne de commande.

## Limites

Ce solveur couvre le cas elliptique. Les orbites paraboliques et hyperboliques nécessitent des équations adaptées. La précision dépend de la tolérance et du nombre maximal d’itérations configurés dans le script.

## Auteur

Projet personnel d’apprentissage en mécanique orbitale et en programmation Python.