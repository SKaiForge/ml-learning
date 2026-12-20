import numpy as np


def stable_softmax(x):
    values = np.asarray(x)
    assert values.ndim > 0, "should have at least 1 dimension"
    shifted_values = values - values.max(axis=-1, keepdims=True)
    val_exp = np.exp(shifted_values)
    softmax = val_exp / val_exp.sum(axis=-1, keepdims=True)
    return softmax

def cross_entropy_from_logits(logits, targets):
    shifted = logits - logits.max(axis=-1, keepdims=True)
    log_prob = shifted - np.log(np.exp(shifted).sum(axis=1, keepdims=True))
    ce = float(-log_prob

def cross_entropy_from_logits(logits: np.ndarray, target: np.ndarray):
    logits = np.asarray(logits)
    target = np.asarray(target)
    if logits.ndim != 2 or target.shape != (logits.shape[0],):
        raise ValueError("Logits(N,d) and tagret shape(N,1) should match.")

    shifted = logits - logits.max(axis=1, keepdims=True)
    log_prob = shifted - np.log(np.exp(shifted).sum(axis=1, keepdims=True))
    ce = float(-log_prob[np.arange(logits.shape[0]), target].mean())
    return ce
    
