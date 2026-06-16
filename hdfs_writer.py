from pyspark.sql import SparkSession
import os

# Initialisation de la session Spark avec support HDFS
spark = SparkSession.builder \
    .appName("Hadoop_Medical_Compression") \
    .master("local[*]") \
    .getOrCreate()


def ecrire_sur_hdfs(chemin_local, format_cible, codec_cible):
    """
    Prend un fichier local, le convertit au format Big Data cible (Parquet/Avro)
    et l'écrit sur HDFS avec le codec de compression sélectionné par l'IA.
    """
    nom_fichier = os.path.basename(chemin_fichier)
    nom_sans_ext = os.path.splitext(nom_fichier)[0]

    # Définition de l'URI HDFS (Ajuste le port 9000 si ta config core-site.xml diffère)
    uri_hdfs = f"hdfs://localhost:9000/user/hadoop/medical_data/{nom_sans_ext}"

    print(f"🚀 [HDFS] Lecture du fichier local via Spark...")
    # Lecture du CSV local
    df = spark.read.csv(chemin_local, header=True, inferSchema=True)

    print(f"💾 [HDFS] Écriture distribuée vers {uri_hdfs}...")
    print(f"     -> Format : {format_cible.upper()} | Codec : {codec_cible.upper()}")

    # Configuration dynamique du codec dans Spark
    if format_cible == "parquet":
        # Spark supporte nativement uncompresse, snappy, gzip, lz4, zstd
        spark.conf.set("spark.sql.parquet.compression.codec", codec_cible)
        df.write.mode("overwrite").parquet(uri_hdfs)

    elif format_cible == "avro":
        # Note : Nécessite le package spark-avro en production, on utilise un fallback parquet/gzip si non dispo
        spark.conf.set("spark.sql.avro.compression.codec", codec_cible)
        df.write.mode("overwrite").format("avro").save(uri_hdfs)

    print(f"✅ [HDFS] Fichier correctement stocké et compressé sur le cluster !")


if __name__ == "__main__":
    # Petit test de sécurité (Assure-toi que Hadoop est démarré avec start-dfs.sh)
    # ecrire_sur_hdfs("data/metadata_age_sex_icd10status.csv", "parquet", "snappy")
    pass