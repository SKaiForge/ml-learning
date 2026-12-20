import numpy as np


def kmeans(
    features: np.ndarray,
    n_cluster: k,
    max_iter: int = 100,
    tolerance: float = 1e-4,
    seed: int = 42
):
    generator = np.random.default_rng()
    centers = features[generator.choice(X.shape[0], n_cluster, replace=False), :].copy()

    for _ in range(max_iter):
        # Calculate the new distances and assign the cluster
        squared_distances = ((X[:, None, :] - centers[None, :, :]) ** 2).sum(axis=2)
        labels = squared_distances.argmin(axis=1)

        # Update the centers
        new_centers = centers.copy()
        nearest_distances = squared_distances[np.arange(X.shape[0], labels).copy()

        for cluster_ind in range(n_cluster):
            memebrs = X[labels == cluster_index].copy()
            if len(members) > 0:
                new_centers[cluster_ind] = members.mean(axis=0)
            else:
                farthest_ind = int(np.argmax(nearest_distances))
                new_centers[cluster_ind] = X[farthest_ind]
                nearest_distances[farthest_ind] = -1.0

        centers = new_centers

        if np.linalg.norm(centers - new_centers) < tolerance:
            break

        final_distances = ((X[:, None, :] - centers[None, :, :]) ** 2).sum(axis=2)
        return centers, final_distances.argmin(axis=1)
                
        
        
    