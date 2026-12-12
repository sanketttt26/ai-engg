import numpy as np

def cosine_similarity(a,b):
    return np.dot(a,b)/ (
        np.linalg.norm(a) * np.linalg.norm(b)
    )
a = np.array([1,2,3])
b = np.array([3,4,5])

print(cosine_similarity(a,b))
