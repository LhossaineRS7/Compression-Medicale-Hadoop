import os
import gzip
import bz2
import time


def fitness_function(ratio_compression, temps_execution, alpha=0.5, beta=0.5):
    """
    Calcule le score de performance (plus le score est BAS, meilleur est le choix).
    alpha : importance accordée à l'espace disque.
    beta  : importance accordée à la vitesse du processeur.
    """
    # Formule mathématique d'arbitrage
    return (alpha * ratio_compression) + (beta * (temps_execution * 1000))  # Temps converti en ms


def optimiser_hybride(chemin_fichier, entropie):
    """
    Métaheuristique qui utilise l'entropie (ML) pour élaguer l'espace de recherche
    et applique une fonction fitness pour élire la meilleure configuration.
    """
    taille_originale = os.path.getsize(chemin_fichier)
    with open(chemin_fichier, 'rb') as f:
        donnees = f.read()

    # AMORÇAGE ML : Si l'entropie est très basse, on sait que l'espace est la priorité.
    # On ajuste les poids alpha et beta dynamiquement.
    if entropie < 2.5:
        alpha, beta = 0.7, 0.3  # Priorité forte à l'économie d'espace
    else:
        alpha, beta = 0.3, 0.7  # Priorité à la vitesse CPU (flux chaud/véloce)

    meilleur_score = float('inf')
    meilleure_config = None

    # Espace de recherche exploré par la métaheuristique
    espace_recherche = [
        ('gzip', 3), ('gzip', 6), ('gzip', 9),
        ('bz2', 1), ('bz2', 5), ('bz2', 9)
    ]

    print(f"🧬 Lancement de la métaheuristique (Alpha={alpha}, Beta={beta})...")

    for codec, niveau in espace_recherche:
        t0 = time.perf_counter()
        if codec == 'gzip':
            data_comp = gzip.compress(donnees, compresslevel=niveau)
        else:
            data_comp = bz2.compress(donnees, compresslevel=niveau)
        t_exec = time.perf_counter() - t0

        ratio = (len(data_comp) / taille_originale) * 100
        score = fitness_function(ratio, t_exec, alpha, beta)

        print(f"   -> Test [{codec.upper()} - Niveau {niveau}] : Score Fitness = {score:.2f}")

        if score < meilleur_score:
            meilleur_score = score
            meilleure_config = (codec, niveau, ratio, t_exec)

    return meilleure_config


if __name__ == "__main__":
    fichier = "data/train_dicom_metadata_cleaned.csv"
    # On lui injecte l'entropie réelle trouvée par ton profiler (2.1548)
    entropie_reelle = 2.1548

    meilleur = optimiser_hybride(fichier, entropie_reelle)

    print("\n" + "=" * 50)
    print("🏆 CONFIGURATION SÉLECTIONNÉE PAR LA MÉTAHEURISTIQUE")
    print("=" * 50)
    print(f"🔹 Codec idéal : {meilleur[0].upper()}")
    print(f"🔹 Niveau d'optimisation : {meilleur[1]}")
    print(f"🔹 Ratio de stockage : {meilleur[2]:.2f}% de la taille initiale")
    print(f"🔹 Temps d'exécution : {meilleur[3]:.4f} sec")
    print("=" * 50)