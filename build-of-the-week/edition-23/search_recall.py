"""Edition 23 Build of the Week: exact search vs partition (IVF-style) search.

Standard library only. Builds random unit vectors, runs an exact search,
then a cluster-partition search, and prints recall@10 for each setting of
how many clusters the partition search visits (nprobe).
"""
import math, random, time

random.seed(23)
N, D, K = 4000, 64, 10
CLUSTERS = 32

def rand_vec():
    v = [random.gauss(0, 1) for _ in range(D)]
    n = math.sqrt(sum(x * x for x in v))
    return [x / n for x in v]

def dot(a, b):
    return sum(x * y for x, y in zip(a, b))

docs = [rand_vec() for _ in range(N)]
query = rand_vec()

# Exact search: score every document.
t0 = time.time()
exact = sorted(range(N), key=lambda i: -dot(query, docs[i]))[:K]
exact_ms = (time.time() - t0) * 1000

# Build clusters: assign each doc to the nearest of CLUSTERS random centres.
centres = [rand_vec() for _ in range(CLUSTERS)]
buckets = [[] for _ in range(CLUSTERS)]
for i, v in enumerate(docs):
    c = max(range(CLUSTERS), key=lambda j: dot(v, centres[j]))
    buckets[c].append(i)

# Rank clusters by closeness to the query, then search only the first nprobe.
order = sorted(range(CLUSTERS), key=lambda j: -dot(query, centres[j]))

print(f"exact search: {exact_ms:.1f} ms, recall@10 = 1.00 (it is the standard)")
for nprobe in (1, 2, 4, 8):
    t0 = time.time()
    cand = [i for c in order[:nprobe] for i in buckets[c]]
    found = sorted(cand, key=lambda i: -dot(query, docs[i]))[:K]
    ms = (time.time() - t0) * 1000
    recall = len(set(found) & set(exact)) / K
    print(f"nprobe={nprobe}: checked {len(cand)} of {N} docs, {ms:.1f} ms, recall@10 = {recall:.2f}")
print("Raise nprobe and recall rises while the time saved falls. That trade-off is the whole design of a vector database.")
