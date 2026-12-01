# Edition 17 Build of the Week — Search Your Own Notes by Meaning

Time: about 30 minutes. Cost: $0. Runs on your own machine; no cloud account.

You build a tiny semantic search: it embeds your text files once, embeds your
question the same way, and ranks the files by cosine similarity — the method
in Edition 17's explainer.

## What you need

- Python 3.10 or newer
- A folder of `.txt` or `.md` notes

## Steps

1. Install the library:

   ```bash
   pip install sentence-transformers
   ```

2. Save this as `search.py` next to your notes folder:

   ```python
   import glob, sys
   import numpy as np
   from sentence_transformers import SentenceTransformer

   model = SentenceTransformer("all-MiniLM-L6-v2")  # Apache-2.0 model
   files = sorted(glob.glob("notes/*.txt") + glob.glob("notes/*.md"))
   texts = [open(f, encoding="utf-8").read() for f in files]
   doc_vecs = model.encode(texts, normalize_embeddings=True)

   question = " ".join(sys.argv[1:]) or "how do I reset my login?"
   q_vec = model.encode([question], normalize_embeddings=True)[0]

   scores = doc_vecs @ q_vec  # cosine similarity, vectors are normalized
   for i in np.argsort(-scores)[:5]:
       print(f"{scores[i]:.3f}  {files[i]}")
   ```

3. Run it with a question in your own words:

   ```bash
   python search.py "forgot my password and cannot sign in"
   ```

4. Check the result: the top file should be the note about passwords, even if
   it shares no words with your question. That gap — meaning matched, words
   not matched — is exactly what an embedding buys you over keyword search.

## Notes

- The first run downloads the model (about 90 MB). Later runs work offline.
- Vectors from one model live in that model's own space. If you change the
  model, run the script again so every file is embedded by the same model.
- For thousands of files, add an approximate index (FAISS or hnswlib). For a
  notes folder, the plain comparison above is fast enough.

Source for the method: Redis, "Vector Embeddings Explained" —
https://redis.io/blog/vector-embeddings-explained/
