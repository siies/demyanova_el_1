#!/bin/bash

# Не перезаписываем уже существующие файлы.
set -o noclobber
created=0
status=0

for i in {1..10}; do
    file="test${i}.txt"
    if [[ -e "$file" || -L "$file" ]]; then
        printf 'Файл уже существует: %s\n' "$file" >&2
        status=1
        break
    fi
    if ! ( : > "$file" ); then
        status=1
        break
    fi
    created=$i
done

while [ "$created" -gt 0 ]; do
    rm -- "test${created}.txt" || status=1
    created=$((created - 1))
done

exit "$status"
