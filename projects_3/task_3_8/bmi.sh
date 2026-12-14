#!/bin/bash

if ! read -r -p "Масса (кг): " weight || ! read -r -p "Рост (м): " height; then
    echo "Нужно ввести массу и рост." >&2
    exit 1
fi

if ! bmi=$(LC_ALL=C awk -v weight="${weight/,/.}" -v height="${height/,/.}" '
    BEGIN {
        number = "^([0-9]+([.][0-9]+)?|[.][0-9]+)$"
        if (weight !~ number || height !~ number || weight + 0 <= 0 || height + 0 <= 0) {
            exit 1
        }
        printf "%.0f\n", int(weight / (height * height))
    }
'); then
    echo "Масса и рост должны быть положительными числами." >&2
    exit 1
fi

echo "Индекс массы тела: $bmi"
