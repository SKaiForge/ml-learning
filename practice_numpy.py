logits: (B, T, C)
labels: (B, T)
masks: (B, T) 

def calculate_metrics(logits, labels, masks):
    logits = np.asarray(logits)
    labels = np.asarray(labels)

    assert logits.ndim == 3, "logits must have shape (B T, C)"
    B, T, C = logits.shape
    assert C > 0, "logits must contain atleast 1 class"
    assert labels.shape == (B,T), "lables must have shape (B, T)"
    assert np.issubdtype(labels.dtype, np.integer), "labels must be integer class indices"
    assert np.all(np.isfinite(predictions)), "logits must contain finite values"
    
    mask = target != -100
    predictions = logits.reshape(-1, C).argmax(axis=1)
    targets = labels.reshape(-1)

    predictions = predictions[mask]
    targets = targets[mask]

    tp = np.zeros(C, dtype=np.int64)
    fp = np.zeros(C, dtype=np.int64)
    fn = np.zeros(C, dtype=np.int64)

    for _ in range(C):
        predicted_c = predicted == c
        actual_c = actual == c
        tp[c] = np.sum(predicted_c & actual_c)
        fp[c] = np.sum(predicted_c & ~actual_c)
        fn[c] = np.sum(~predicted_c & actual_c)

    precision = np.divide(
        tp,
        tp+fp,
        out=np.zeros(C, dtype=float64),
        where=(tp+fp) != 0
    )

    