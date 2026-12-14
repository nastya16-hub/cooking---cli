#!/bin/bash

echo "Запуск CookingCLI..."

export PYTHONPATH=src

python main.py \
    --input data/input.txt \
    --output data/output.txt \
    --thickness 3 \
    --sauce "терияки" \
    --temperature 200

echo "Демонстрация завершена."