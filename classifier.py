import numpy as np
from sklearn.tree import DecisionTreeClassifier
import joblib

# 1. Génération d'un mini-dataset d'entraînement (Simulé à partir de nos flux médicaux)
# Caractéristiques [Taille (Ko), Entropie]
X_train = np.array([
    [3.93, 4.1819],     # Profil type : Petit dossier clinique
    [4.50, 4.3000],     # Profil type : Petit dossier clinique variante
    [119.31, 2.1548],   # Profil type : Métadonnées DICOM (Ultra répétitif)
    [150.00, 2.2000],   # Profil type : Métadonnées DICOM variante
    [100480.86, 3.3456],# Profil type : Séries temporelles ECG (Lourd, moyen)
    [95000.00, 3.4000]   # Profil type : Séries temporelles ECG variante
])

# Classes cibles (Stratégies) :
# 0 = VITESSE CPU PRIORITAIRE (Petits fichiers / Haute entropie)
# 1 = ÉCONOMIE D'ESPACE CRITIQUE (Forte redondance / Basse entropie)
# 2 = COMPROMIS ÉQUILIBRÉ (Séries temporelles / Flux volumineux)
y_train = np.array([0, 0, 1, 1, 2, 2])

print("🧠 Entraînement du modèle de Machine Learning (Decision Tree)...")

# 2. Création et entraînement du classifieur
modele = DecisionTreeClassifier(random_state=42)
modele.fit(X_train, y_train)

# 3. Sauvegarde du modèle entraîné pour l'utiliser dans le pipeline principal
joblib.dump(modele, 'moteur_ia.pkl')
print("💾 Modèle sauvegardé avec succès sous le nom 'moteur_ia.pkl' !")

# --- TEST DE PRÉDICTION ---
# On simule un tout nouveau fichier médical qui arrive (Ex: 120 Ko, Entropie de 2.15)
nouveau_fichier = np.array([[120.00, 2.15]])
prediction = modele.predict(nouveau_fichier)[0]

mapping_strategies = {
    0: "VITESSE CPU PRIORITAIRE",
    1: "ÉCONOMIE D'ESPACE CRITIQUE",
    2: "COMPROMIS ÉQUILIBRÉ (DATA STREAMING)"
}

print(f"\n🔮 Test de prédiction sur un nouveau fichier de 120 Ko (Entropie 2.15) :")
print(f" -> Stratégie d'optimisation prédite par l'IA : {mapping_strategies[prediction]}")