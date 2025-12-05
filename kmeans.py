import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
import seaborn as sns
from sklearn.cluster import KMeans
from sklearn.decomposition import PCA
from sklearn.metrics import adjusted_rand_score, silhouette_score
from sklearn.pipeline import Pipeline
from sklearn.preprocessing import LabelEncoder, MinMaxScaler

# Dataset used: https://archive.ics.uci.edu/ml/machine-learning-databases/00401/TCGA-PANCAN-HiSeq-801x20531.tar.gz

def KMeansTrain():

    print("Read dataset ")
    print("------------------")
    datafile = "data/TCGA-PANCAN-HiSeq-801x20531/data.csv"
    labels_file = "data/TCGA-PANCAN-HiSeq-801x20531/labels.csv"
    print(f"Datafile: {datafile} Labels: {labels_file}")
    print("------------------")

    data = np.genfromtxt(
        datafile, delimiter=",", usecols=range(1, 20532), skip_header=1
    )

    true_label_names = np.genfromtxt(
        labels_file, delimiter=",", usecols=(1,), skip_header=1, dtype=str
    )
    print("------------------\n")
    print("Sample:\n")
    print(data[:5, :3])
    print("true labels for above: \n")
    print(true_label_names[:5])
    print("------------------\n")

    label_encoder = LabelEncoder()

    true_labels = label_encoder.fit_transform(true_label_names)

    print("\nTrue Labels Values:")
    print(true_labels[:5])

    print("\nTrue Labels Classes: ")
    print(label_encoder.classes_)

    n_clusters = len(label_encoder.classes_)
    print(f"\nNum of clusters: {n_clusters}")

    
    preprocessor = Pipeline(
        [
            ("scaler", MinMaxScaler()),
            ("pca", PCA(n_components=2, random_state=42)),
        ]
    )
    clusterer = Pipeline(
        [
            (
                "kmeans",
                KMeans(
                    n_clusters=n_clusters,
                    init="k-means++",
                    n_init=50,
                    max_iter=500,
                    random_state=42,
                ),
            ),
        ]
    )

    pipe = Pipeline([("preprocessor", preprocessor), ("clusterer", clusterer)])
    print("\nPipe: ")
    print(pipe.fit(data))
    preprocessed_data = pipe["preprocessor"].transform(data)
    predicted_labels = pipe["clusterer"]["kmeans"].labels_
    print(silhouette_score(preprocessed_data, predicted_labels))
    adjusted_rand_score(true_labels, predicted_labels)

    pcadf = pd.DataFrame(
        pipe["preprocessor"].transform(data),
        columns=["component_1", "component_2"],
    )

    pcadf["predicted_cluster"] = pipe["clusterer"]["kmeans"].labels_
    pcadf["true_label"] = label_encoder.inverse_transform(true_labels)

    plt.style.use("fivethirtyeight")
    plt.figure(figsize=(8, 8))

    scat = sns.scatterplot(
        x="component_1",
        y="component_2",
        s=50,
        data=pcadf,
        hue="predicted_cluster",
        style="true_label",
        palette="Set2",
    )

    scat.set_title("Clustering results from TCGA Pan-Cancer\nGene Expression Data")
    plt.legend(bbox_to_anchor=(1.05, 1), loc=2, borderaxespad=0.0)

    plt.show()

