import os
import math
import numpy as np


def calculer_entropie(chemin_fichier, taille_echantillon=8192):
    """
    Calcule l'entropie de Shannon sur les premiers octets du fichier.
    Une entropie proche de 0 signifie une forte redondance (facile à compresser).
    Une entropie proche de 8 signifie un désordre maximal.
    """
    if not os.path.exists(chemin_fichier):
        return 0

    with open(chemin_fichier, 'rb') as f:
        octets = f.read(taille_echantillon)

    if not octets:
        return 0

    # Compter les occurrences de chaque valeur d'octet (0 à 255)
    comptage = np.zeros(256)
    for o in octets:
        comptage[o] += 1

    # Calcul de la formule de Shannon
    entropie = 0
    taille = len(octets)
    for c in comptage:
        if c > 0:
            p = c / taille
            entropie -= p * math.log2(p)

    return entropie


def profiler_dossier(dossier_data):
    """Parcourt le dossier data et affiche les caractéristiques de chaque fichier."""
    print("=" * 65)
    print(f"{'FICHIER':<35} | {'TAILLE (Ko)':<12} | {'ENTROPIE':<8}")
    print("=" * 65)

    for fichier in os.listdir(dossier_data):
        chemin_complet = os.path.join(dossier_data, fichier)
        if os.path.isfile(chemin_complet):
            taille_ko = os.path.getsize(chemin_complet) / 1024
            entropie = calculer_entropie(chemin_complet)
            print(f"{fichier:<35} | {taille_ko:<12.2f} | {entropie:<8.4f}")

    print("=" * 65)


# Lancement de l'analyse sur ton dossier data
if __name__ == "__main__":
    profiler_dossier("data")