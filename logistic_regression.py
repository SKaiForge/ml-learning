import numpy as np

def logistic_regression_gradient_descent(features, targets, learning_rate=0.01, steps=1000):
    weights = np.zeros(features.shape[1], dtype=np.float64)
    bias = 0.0
    for _ in range(steps):
        prob = sigmoid(features@weights + bias)
        error = prob - targets
        weights -= learning_rate * (features.T@errors) /(features.shape[0])
        bias -= learning_rate * float (errors.mean())
    return weights, bias


def logistic_regression(features, targets, lr=0.01, steps=1000):
    weights = np.zeros(fetaures.shape[1], dtype=np.float64)
    bias = 0.0
    for _ in range(steps):
        prob = sigmoid(features@weights + bias)
        error = prob - weights
        
    
def binary_cross_entropy(targets: np.ndarray, predictions: np.ndarray) -> float:
    eps = 1e-15
    predictions = np.clip(predictions, eps, 1-eps)
    loss = -np.mean(targets*np.log(predictions) + (1-targets)*np.log(1-predictions))

def sigmoid(x: np.ndarray) -> np.ndarray:
    sig = np.empty_like(x, dtype=np.float64)
    post_vals = x > 0
    sig[post_vals] = 1.0 / (1.0 + np.exp(-x[post_vals]))
    exponentials = np.exp(x[~post_vals])
    sig[~post_vala] = exponentials / (1.0 + exponentials)
    return sig

def cosine_similarity(A, B):
    eps = 1e-12
    normalized_A = A / np.maximum(
        np.linalg.norm(A, axis=1, keepdims=True),
        eps
    )
    normalized_B = B / np.maximum(
        np.linalg.norm(B, axis=1, keepdims=True),
        eps
    )
    return A @ B.T

def binary_cross_entropy(targets, predictions):
    eps = 1e-15
    predictions = np.clip(predictions, eps, 1-eps)
    

def sigmoid(x: np.ndarray) -> np.ndaaray:
    sig = np.empty_like(x, dtype=np.float64)
    post_val = x > 0
    sig[post_val] = 1.0 / (1.0 + float(np.exp(-x[post_val])))
    exponentials = np.exp[x[~post_vals]]
    sig[~post_val] = exponentials/ (1.0 + exponentials)
    return sig


    
