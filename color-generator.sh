#!/bin/bash

OLD_DIR="$(pwd)"
cd "$(dirname "${BASH_SOURCE[0]}")"

SCRIPT_DIR="$(pwd)"
MODEL_PATH="$SCRIPT_DIR/color_model.pkl"
TRAIN_PATH="$SCRIPT_DIR/train.py"
RUN_PATH="$SCRIPT_DIR/generate.py"

if [ ! -e "$MODEL_PATH" ]; then
  python $TRAIN_PATH
fi

python $RUN_PATH $1

cd $OLD_DIR
