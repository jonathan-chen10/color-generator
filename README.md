# AI-Powered Color Generator

This utility generates a color matching the given string -- so you can finally answer the question "What color is math?"

## Quick Start

Dependencies are listed in `requirements.txt`. Install via `pip install -r requirements.txt`, you may want them in a virtual env first.

To run, you can do `bash color-generator.sh "string"`, which will automatically build the model if it does not already exist and run it on the desired string.

## Details

The model uses a sentence embedding (currently `clip-ViT-B-32`) to embed the string input to a vector. Then a MLPRegressor is trained on a small dataset of 1000 colors (from CSS and XKCD color survey, see sources [here](/Users/jonchen/Documents/projects/color-generator/preprocessing/sources/README.md)) to map the embedding to RGB color.

I hope to explore this project further by trying to add explainability for the accuracy of strings in the training data (matches well, e.g. "blue"), strings not in the training data but close to them (which have varying degrees of unpredictability).
