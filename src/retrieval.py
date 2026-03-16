from sentence_transformers import SentenceTransformer
import faiss
import numpy as np

class CodeRetriever:

    
    def __init__(self, files):
        self.model = SentenceTransformer("all-MiniLM-L6-v2")

        texts = list(files.values())

        if len(texts) == 0:
             raise ValueError("No project files found to index.")

        self.embeddings = self.model.encode(texts)


        self.embeddings = np.array(self.embeddings)

        if self.embeddings.ndim == 1:
            self.embeddings = self.embeddings.reshape(1, -1)

        dim = self.embeddings.shape[1]
        self.index = faiss.IndexFlatL2(dim)
        self.index.add(self.embeddings)

        self.texts = texts

    def search(self, query, k=3):

        q_emb = self.model.encode([query])
        distances, indices = self.index.search(q_emb, k)

        return [self.texts[i] for i in indices[0]]
