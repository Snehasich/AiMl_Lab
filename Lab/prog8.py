import matplotlib.pyplot as plt
import pandas as pd
from sklearn.cluster import KMeans
from sklearn.decomposition import PCA
from sklearn.preprocessing import StandardScaler

df = pd.read_csv('load_breast_cancer_wisconson.csv')

x = df.drop(columns=['diagnosis']).values
y = df['diagnosis'].values

scaler = StandardScaler()
x_scaled = scaler.fit_transform(x)

kmeans = KMeans(n_clusters=2, random_state=42)
y_kmeans = kmeans.fit_predict(x_scaled)

pca = PCA(n_components = 2)
x_pca = pca.fit_transform(x_scaled)

plt.figure(figsize=(8,6))
plt.scatter(x_pca[y_kmeans == 0,0], x_pca[y_kmeans == 0,1], s=50, c='red', label='Cluster 1 (Malignant)')
plt.scatter(x_pca[y_kmeans == 1,0], x_pca[y_kmeans == 1,1], s=50, c='blue', label='Cluster 2 (Benign)')

centers = kmeans.cluster_centers_
centers_pca = pca.transform(centers)
plt.scatter(centers_pca[:, 0], centers_pca[:,1], s=200, c='yellow', marker='x', label='Centroids')

plt.xlabel('Principal Component 1')
plt.ylabel('Principal Component 2')
plt.title('k-means Clustering on Breast Cancer Dataset(PCA)')
plt.legend()
plt.show()