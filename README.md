# Medical Data Compression Pipeline for Hadoop
![Python](https://img.shields.io/badge/Python-3.8+-blue.svg)
![Hadoop](https://img.shields.io/badge/Apache%20Hadoop-3.x-yellow.svg)
![Spark](https://img.shields.io/badge/PySpark-Active-orange.svg)
![Machine Learning](https://img.shields.io/badge/Scikit--Learn-ML-green.svg)

## 🛠️ Tech Stack & Infrastructure
* **Storage Layer:** Native Single-Node Apache Hadoop (HDFS) deployed on Linux.
* **Processing Layer:** Apache Spark (PySpark) with Parquet columnar storage.
* **AI Core:** Scikit-Learn (Decision Trees) & custom Metaheuristic Optimization.
* **Environment:** Java OpenJDK 17, Linux.

This project implements an intelligent pipeline for compressing and storing medical data in a Hadoop HDFS cluster. It uses a machine learning model to predict the best compression strategy and a metaheuristic to find the optimal compression configuration.

## Project Structure

- `main.py`: The main entry point of the application. It orchestrates the entire pipeline.
- `classifier.py`: This script trains the machine learning model used to predict the compression strategy.
- `evaluate.py`: Generates a performance report comparing the hybrid approach with a standard one.
- `moteur_ia.pkl`: The pre-trained machine learning model.
- `optimizer.py`: Evaluates the performance of different compression codecs.
- `profiler.py`: Calculates the Shannon entropy of files to estimate their compressibility.
- `metaheuristic.py`: Implements the metaheuristic optimization to find the best compression configuration.
- `hdfs_writer.py`: Handles writing the compressed data to HDFS.
- `data/`: A directory containing the medical data to be processed.
- `rapport_output/`: This directory will contain the output of the performance evaluation.
- `requirements.txt`: A list of the Python packages required to run the project.
- 
## 📊 Datasets & Data Sources
This project processes three distinct types of complex medical data to simulate a real-world hospital data lake ingestion:

1. **High-Frequency Time Series (ECG):**
   - File: `mitbih_test.csv`
   - Source: [MIT-BIH ECG Heartbeat Categorization Dataset](https://www.kaggle.com/datasets/shayanfazeli/heartbeat)
2. **Medical Imaging Metadata (DICOM):**
   - File: `train_dicom_metadata_cleaned.csv`
   - Source: [VinBigData Chest X-ray Abnormalities Detection](https://www.kaggle.com/c/vinbigdata-chest-xray-abnormalities-detection)
3. **Tabular Clinical Records (ICD-10):**
   - File: `metadata_age_sex_icd10status.csv`
   - Source: Derived from [PTB-XL Clinical Database](https://physionet.org/content/ptb-xl/)

### Using Your Own Data
To process your own CSV files, simply place them inside the `data/` directory. The pipeline will automatically detect and process any `.csv` file in this folder when you run `python main.py`.

## 🏗️ Architecture Highlight: Native Linux Deployment
this project runs on a **natively configured Single-Node Hadoop Cluster** directly on a Linux environment. It handles custom daemon configurations (NameNode, DataNode) and SSH key authentications...
## 🏆 Key Performance Results
The hybrid AI pipeline significantly outperforms standard static compression methods, eliminating CPU bottlenecks during data ingestion.

![Performance Comparison](rapport_output/comparatif_performances.png)

* **+70% Speed Increase:** On heavy time-series data (ECG signals), the pipeline dynamically selected a lighter compression level, reducing processing time from 18.2s to 5.4s.
* **7x Storage Reduction:** On highly compressible clinical metadata, the metaheuristic prioritized space, achieving a 7.00x compression ratio using BZ2.
## How it Works

The pipeline processes each CSV file in the `data` directory as follows:

1.  **Profiling**: The `profiler.py` script calculates the file's size and Shannon entropy.
2.  **Strategy Prediction**: A pre-trained machine learning model (`moteur_ia.pkl`) predicts the optimal compression strategy (e.g., prioritize CPU speed, storage space, or a balanced approach) based on the file's characteristics.
3.  **Metaheuristic Optimization**: The `metaheuristic.py` script uses a fitness function to evaluate different compression codecs (Gzip, BZ2) and compression levels. The fitness function is dynamically weighted based on the predicted strategy, allowing the system to adapt to different data types.
4.  **HDFS Storage**: The `hdfs_writer.py` script takes the optimally compressed data and writes it to the Hadoop HDFS cluster in Parquet format.

## How to Run

### Prerequisites

- Python 3.8+
- Java 17
- A running Hadoop cluster with HDFS. Make sure that HDFS is running and accessible.

### Installation

1.  **Clone the repository:**
    ```bash
    git clone https://github.com/your-username/your-repository-name.git
    cd your-repository-name
    ```
2.  **Create a virtual environment:**
    ```bash
    python3 -m venv venv
    source venv/bin/activate
    ```
3.  **Install the required packages:**
    ```bash
    pip install -r requirements.txt
    ```

### Running the Application

1.  **Train the Model**: If the `moteur_ia.pkl` file is not present, you need to train the machine learning model by running:
    ```bash
    python classifier.py
    ```
2.  **Run the Pipeline**: To start the compression pipeline, execute the `main.py` script:
    ```bash
    python main.py
    ```

The script will then process all the CSV files in the `data` directory and store them in HDFS.

### Generating the Performance Report

To generate a report that compares the performance of the intelligent hybrid pipeline against a standard approach, run:

```bash
python evaluate.py
```

This will print a comparison table to the console and save a performance graph as a PNG image in the `rapport_output` directory.
