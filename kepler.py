"""Résout l'équation de Kepler elliptique par la méthode de Newton."""

import math


def kepler(
    anomalie_moyenne: float,
    excentricite: float,
    tolerance: float = 1e-12,
    iterations_max: int = 50,
) -> float:
    """Retourne l'anomalie excentrique en radians, normalisée dans [0, 2π)."""
    if not math.isfinite(anomalie_moyenne):
        raise ValueError("L'anomalie moyenne doit être un nombre fini.")
    if not math.isfinite(excentricite) or not 0 <= excentricite < 1:
        raise ValueError("L'excentricité doit être comprise entre 0 inclus et 1 exclu.")
    if not math.isfinite(tolerance) or tolerance <= 0:
        raise ValueError("La tolérance doit être positive.")
    if iterations_max <= 0:
        raise ValueError("Le nombre maximal d'itérations doit être positif.")

    M = anomalie_moyenne % (2 * math.pi)
    E = M if excentricite < 0.8 else math.pi

    for _ in range(iterations_max):
        residu = E - excentricite * math.sin(E) - M
        derivee = 1 - excentricite * math.cos(E)
        correction = residu / derivee
        E -= correction
        if abs(correction) <= tolerance:
            return E % (2 * math.pi)

    residu = E - excentricite * math.sin(E) - M
    if abs(residu) <= tolerance:
        return E % (2 * math.pi)
    raise RuntimeError(
        f"La méthode n'a pas convergé en {iterations_max} itérations "
        f"(résidu : {residu:.3g})."
    )


def main() -> None:
    print("=== Solveur de l'équation de Kepler ===")
    try:
        M_deg = float(input("Anomalie moyenne M (degrés) : "))
        excentricite = float(input("Excentricité e (0 ≤ e < 1) : "))
        E_rad = kepler(math.radians(M_deg), excentricite)
    except ValueError as erreur:
        print(f"Erreur : {erreur}")
        return
    except RuntimeError as erreur:
        print(f"Erreur : {erreur}")
        return

    E_deg = math.degrees(E_rad)
    print("\n--- Résultat ---")
    print(f"Anomalie excentrique E : {E_rad:.10f} rad")
    print(f"Anomalie excentrique E : {E_deg:.8f}°")


if __name__ == "__main__":
    main()
