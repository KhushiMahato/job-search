import numpy as np
from fastembed import TextEmbedding

model = TextEmbedding("sentence-transformers/all-MiniLM-L6-v2")

def embed(text: str) -> np.ndarray:
    vec = np.array(list(model.embed([text]))[0], dtype=np.float32)
    return vec / np.linalg.norm(vec)

def to_blob(vec: np.ndarray) -> bytes:
    return vec.tobytes()

def from_blob(blob: bytes) -> np.ndarray:
    return np.frombuffer(blob, dtype=np.float32)
