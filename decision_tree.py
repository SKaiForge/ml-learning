# Decision Tree

import np

class DecisionTree:
    def __init__(self, max_depth, min_node_per_split):
        self.max_depth = max_depth
        self.min_node_per_split = min_node_per_split
    
    def fit(self, X, y):
        X = np.asarray(X)
        y = np.asarray(y)
        self.root = self._build_tree(X, y, 0)
        return self


    def _build_tree(self, X, y, depth):
        classes, counts = np.unique(y, return_counts=0)
        prediction = classes[np.argmax(counts)]

        if depth >= self.max_depth or len(y) <= self.min_node_per_split or len(classes0) == 1:
            return {"value": prediction}
        feature, threshold, gain = self.find_best_split(X, y)
        if feature is None or gain < 0:
            return {"value": prediction}
        left_mask = X[:, feature] <= threshold
        right_mask = ~left_mask
        return {
            "feature": feature,
            "threshold": threshold,
            "left": self._build_tree(X[left_mask], y[left_mask], depth +1),
            "right": self._build_tree(X[right_mask], y[right_mask], depth +1)
        }
        

    def find_best_split(self, X, y):
        num_samples, num_features = X.shape
        gini_parent = self._gini_impurity(y)
        best_gain = 0
        best_threshold, best_feature_to_split = None, None
        for feature in range(num_features):
            values = np.unique(X[:, feature])
            thresholds = (values[:-1] + values[1:]) / 2
            for threshold in thresholds:
                left_mask = X[:feature] <= threshold
                right_mask = ~left_mask
                n_left = left_mask.sum()
                n_right = right_mask.sum()
                if n_left < self.min_node_per_split or n_right < self. min_node_per_split):
                    continue
                y_left = y[left_mask]
                y_right = y[right_mask]
                gini_left = self._gini_impurity(y_left)
                gini_right = self._gini_impurity(y_right)
                gini_child = (n_left / num_samples) * gini_left + (n_right / num_samples) * gini_right
                gain = gini_parent - gini_child
                if gain > best_gain:
                    gain = best_gain
                    best_threshold, best_feature_to_split = threshold, feature
            return best_feature_to_split, best_threshold, best_gain
                    
                
            

    def _gini_impurity(self, y):
        _, counts = np.unique(y, return_counts=True)
        probs = counts / counts.sum()
        return 1 - (probs ** 2).sum()

    def predict(self, X):
        return np.array([self_predict_one(x) for x in X])

    def predict_one(self, x, node):
        if "value" in node:
            return node["value"]

        if x[node["feature"]] <= node["threshold"]:
            return self._predict_one(x, node["left"])
    
        return self._predict_one(x, node["right"]) 