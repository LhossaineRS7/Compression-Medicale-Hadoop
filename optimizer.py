import os
import time
import gzip
import bz2


def evaluer_compression(chemin_fichier):
    """
    Simule et évalue l'impact de différents codecs présents dans Hadoop.
    Retourne la taille compressée et le tempes CPU requis.
    """
    taille_originale = os.path.getsize(chemin_fichier)
    results = {}

    with open(chemin_fichier, 'rb') as f:
        donnees_brutes = f.read()

    # --- Test Codec 1 : GZIP (Standard Hadoop) ---
    t0 = time.perf_counter()
    data_gzip = gzip.compress(donnees_brutes, compresslevel=6)
    t_gzip = time.perf_counter() - t0
    ratio_gzip = (len(data_gzip) / taille_originale) * 100
    results['gzip'] = {'ratio_%': ratio_gzip, 'temps_s': t_gzip}

    # --- Test Codec 2 : BZ2 (Compression forte, CPU intensif dans Hadoop) ---
    t0 = time.perf_counter()
    data_bz2 = bz2.compress(donnees_brutes, compresslevel=5)
    t_bz2 = time.perf_counter() - t0
    ratio_bz2 = (len(data_bz2) / taille_originale) * 100
    results['bz2'] = {'ratio_%': ratio_bz2, 'temps_s': t_bz2}

    return results


if __name__ == "__main__":
    dossier = "data"
    # On teste sur le fichier de métadonnées propre (le plus léger pour commencer)
    fichier_test = os.path.join(dossier, "train_dicom_metadata_cleaned.csv")

    print(f"⚡ Évaluation des codecs sur : {os.path.basename(fichier_test)}...")
    bilan = evaluer_compression(fichier_test)

    for codec, metriques in bilan.items():
        print(f"\n🔹 Codec: {codec.upper()}")
        print(f"  -> Taille finale : {metriques['ratio_%']:.2f}% du fichier initial")
        print(f"  -> Temps d'exécution : {metriques['temps_s']:.4f} secondes")