import pandas as pd

def parse_css_csv(filename):
  df = pd.read_csv(filename)
  df = (df.drop(columns=["Specification"])
        .rename(columns={"Keyword": "name", "RGB hex value": "hex"}))
  return df

def parse_xkcd_colors(filename):
  return pd.read_csv(filename, sep="\t").drop(columns=["Unnamed: 2"])

if __name__ == "__main__":
  df_css = parse_css_csv("sources/cssNamedColors.csv")
  df_xkcd = parse_xkcd_colors("sources/rgb.txt")
  df_final = pd.concat([df_css, df_xkcd], axis=0)
  df_final.to_csv("data.csv", index=False)
