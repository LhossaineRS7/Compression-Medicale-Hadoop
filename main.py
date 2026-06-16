import os
import joblib
import numpy as np
from profiler import calculer_entropie
from metaheuristic import optimiser_hybride  # On cible la fonction exacte qui tourne chez toi

mapping_strategies = {
    0: "VITESSE CPU PRIORITAIRE",
    1: "ÉCONOMIE D'ESPACE CRITIQUE",
    2: "COMPROMIS ÉQUILIBRÉ (DATA STREAMING)"
}


def executer_pipeline_hybride(chemin_fichier):
    print(f"\n📥 Ingestion du fichier : {os.path.basename(chemin_fichier)}")

    # Étape A : Profilage statistique (Features)
    taille_ko = os.path.getsize(chemin_fichier) / 1024
    entropie = calculer_entropie(chemin_fichier)

    # Étape B : Amorçage par Machine Learning
    features = np.array([[taille_ko, entropie]])
    classe_predite = modele_ia.predict(features)[0]
    strategie = mapping_strategies[classe_predite]

    print(f"  🧠 [Étape 1 - ML] Stratégie d'amorçage sélectionnée : {strategie}")

    # Étape C : Optimisation fine par la métaheuristique (On récupère les 4 éléments retournés)
    codec, niveau, ratio, temps = optimiser_hybride(chemin_fichier, entropie)

    print(f"\n  🏆 [Résultat Métaheuristique] Solution élue pour HDFS :")
    print(f"     -> Codec : {codec.upper()} (Niveau {niveau})")
    print(f"     -> Volume compressé : {ratio:.2f}% de la taille initiale")
    print(f"     -> Temps d'exécution : {temps:.4f} secondes")
    print("-" * 75)


if __name__ == "__main__":
    dossier_data = "data"

    # Charger le modèle IA pkl
    if os.path.exists('moteur_ia.pkl'):
        modele_ia = joblib.load('moteur_ia.pkl')
    else:
        raise FileNotFoundError("Le fichier moteur_ia.pkl est introuvable. Re-lance classifier.py d'abord.")

    print("=" * 75)
    print("🚀 PIPELINE DE COMPRESSION HYBRIDE INTELLIGENTE (ML + MÉTAHEURISTIQUE)")
    print("=" * 75)

    # Boucle sur les fichiers CSV de ton dossier data
    for f in os.listdir(dossier_data):
        chemin_complet = os.path.join(dossier_data, f)
        if os.path.isfile(chemin_complet) and f.endswith('.csv'):
            executer_pipeline_hybride(chemin_complet)

    print("=" * 75)