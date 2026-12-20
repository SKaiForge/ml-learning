import numpy as np


def reservoir_sampling(stream, k):
    generator = np.random.default_rng()
    reservoir = []
    for ind, item in enumerate(stream):
        if ind < k:
            reservoir.append(item)

        else:
            j = generator.integer(0, ind)
            if j < k:
                reservoir[j] = item

    return reservoir