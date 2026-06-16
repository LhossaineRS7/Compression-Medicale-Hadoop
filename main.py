import os
import joblib
# Forcer l'utilisation de Java 17 pour PySpark
os.environ["JAVA_HOME"] = "/usr/lib/jvm/java-17-openjdk-amd64"
import numpy as np
from profiler import calculer_entropie
from metaheuristic import optimiser_hybride
from pyspark.sql import SparkSession

# Initialisation de la Session Spark connectée à ton Hadoop Local
spark = SparkSession.builder \
    .appName("Moteur_Compression_Medicale_Hadoop") \
    .master("local[*]") \
    .config("spark.sql.warehouse.dir", "/tmp/spark-warehouse") \
    .getOrCreate()

mapping_strategies = {
    0: "VITESSE CPU PRIORITAIRE",
    1: "ÉCONOMIE D'ESPACE CRITIQUE",
    2: "COMPROMIS ÉQUILIBRÉ (DATA STREAMING)"
}


def pousser_vers_hdfs(chemin_local, codec_elu):
    """ Utilise PySpark pour convertir le CSV local et l'écrire sur HDFS """
    nom_fichier = os.path.basename(chemin_local)
    nom_sans_ext = os.path.splitext(nom_fichier)[0]

    # URL de destination sur ton NameNode Hadoop
    uri_hdfs = f"hdfs://localhost:9000/user/hadoop/medical_data/{nom_sans_ext}"

    print(f"   💾 [Spark -> HDFS] Traitement et transfert vers : {uri_hdfs}")

    # 1. Lecture du fichier local via Spark
    df = spark.read.csv(chemin_local, header=True, inferSchema=True)

    # 2. Configuration dynamique du codec choisi par la métaheuristique
    # Spark accepte : uncompressed, snappy, gzip, zstd
    codec_spark = codec_elu.lower()
    if codec_spark == "bz2":
        # Si la métaheuristique a choisi BZ2, on bascule sur GZIP/ZSTD car Parquet gère mal le BZ2 natif
        codec_spark = "gzip"

    spark.conf.set("spark.sql.parquet.compression.codec", codec_spark)

    # 3. Écriture physique au format Parquet compressé sur HDFS
    df.write.mode("overwrite").parquet(uri_hdfs)
    print(f"   ✅ [HDFS] Blocs de données stockés avec succès !")


def executer_pipeline_hybride(chemin_fichier):
    print(f"\n📥 Ingestion du fichier : {os.path.basename(chemin_fichier)}")

    taille_ko = os.path.getsize(chemin_fichier) / 1024
    entropie = calculer_entropie(chemin_fichier)

    features = np.array([[taille_ko, entropie]])
    classe_predite = modele_ia.predict(features)[0]
    strategie = mapping_strategies[classe_predite]

    print(f"  🧠 [Étape 1 - ML] Stratégie d'amorçage sélectionnée : {strategie}")

    codec, niveau, ratio, temps = optimiser_hybride(chemin_fichier, entropie)

    print(f"  🏆 [Étape 2 - Métaheuristique] Solution élue : {codec.upper()} (Niveau {niveau})")

    # DEPLOY : On pousse le fichier sur Hadoop avec le codec validé
    pousser_vers_hdfs(chemin_fichier, codec)
    print("-" * 75)


if __name__ == "__main__":
    dossier_data = "data"

    if os.path.exists('moteur_ia.pkl'):
        modele_ia = joblib.load('moteur_ia.pkl')
    else:
        raise FileNotFoundError("Moteur IA introuvable. Lance classifier.py d'abord.")

    print("=" * 75)
    print("🚀 PIPELINE HYBRIDE INTELLIGENTE CONNECTÉE À APACHE HADOOP (HDFS)")
    print("=" * 75)

    for f in os.listdir(dossier_data):
        chemin_complet = os.path.join(dossier_data, f)
        if os.path.isfile(chemin_complet) and f.endswith('.csv'):
            executer_pipeline_hybride(chemin_complet)

    print("=" * 75)
    # Fermeture propre de la session Spark
    spark.stop()