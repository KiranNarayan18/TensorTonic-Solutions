import math
from collections import Counter
import numpy as np

def bm25_score(query_tokens: list[str], docs: list[list[str]], k1: float = 1.2, b: float = 0.75) -> np.ndarray:
    """
    Returns a NumPy array with one score per document.
    """
    # Write code here
    N = len(docs)
    avg_dl = np.mean([len(i) for i in docs])

    idf = dict()
    for token in query_tokens:
        df = sum([1 for doc in docs if token in doc])
        idf[token] = math.log(((N - df + 0.5) / (df+0.5)) + 1)

    score = []
    for doc in docs:
        score_q = 0
        denominator = k1*(1-b + (b*len(doc)/avg_dl) )
        for token in query_tokens:
            tf = doc.count(token)
            score_q += idf[token] * tf * (k1+1) / (tf + denominator)
            
        score.append(round(score_q, 6))

    return score