import pickle
import sys
import numpy as np
from sentence_transformers import SentenceTransformer

def eval(model, s):
  #transformer = SentenceTransformer('sentence-transformers/all-MiniLM-L6-v2')
  #transformer = SentenceTransformer("avsolatorio/GIST-small-Embedding-v0")
  transformer = SentenceTransformer("clip-ViT-B-32")
  x = transformer.encode(s).reshape(1, -1)
  return np.clip((model.predict(x) * 255).flatten().round().astype(int), 0, 255)

def hex_output(r, g, b):
  return f"\033[48;2;{r};{g};{b}m   \033[0m #{r:02x}{g:02x}{b:02x}"

if __name__ == "__main__":
  input = sys.argv[1]

  with open("color_model.pkl", "rb") as f:
    model = pickle.load(f)
  
  print(hex_output(*eval(model, input)))

  