import pickle
import pandas as pd
from sentence_transformers import SentenceTransformer
from sklearn.neural_network import MLPRegressor
#from sklearn.linear_model import Ridge


def load_data(filename):
  def to_rgb(hex):
    hex = str(hex)
    return pd.Series({"r": int(hex[1:3], 16), "g": int(hex[3:5], 16), "b": int(hex[5:7], 16)})

  df = pd.read_csv(filename, dtype=str)

  df[["r", "g", "b"]] = df["hex"].apply(to_rgb)
  return df.drop(columns="hex")

def train_model(training_data):
  transformer = SentenceTransformer("clip-ViT-B-32")
  
  xs = transformer.encode(training_data["name"].tolist())
  ys = training_data[['r', 'g', 'b']].to_numpy() / 255.0

  model = MLPRegressor(hidden_layer_sizes=(11, 11), max_iter=9999)
  #model = Ridge(alpha=1.0)
  model.fit(xs, ys)

  return model

if __name__ == "__main__":
  df = load_data("preprocessing/data.csv")
  model = train_model(df)

  with open("color_model.pkl", "wb") as f:
    pickle.dump(model, f)
