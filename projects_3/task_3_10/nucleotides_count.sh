#!/bin/bash

printf '%-20s %7s %7s %7s %7s\n' "Файл" A T G C

for file in *.fasta; do
    if [ ! -f "$file" ] || [ ! -s "$file" ]; then
        continue
    fi

    counts=$(awk '
        /^>/ { next }
        {
            line = toupper($0)
            a += gsub(/A/, "", line)
            t += gsub(/T/, "", line)
            g += gsub(/G/, "", line)
            c += gsub(/C/, "", line)
        }
        END { printf "%7d %7d %7d %7d\n", a, t, g, c }
    ' < "$file") || exit 1
    printf '%-20s %s\n' "$file" "$counts"
done
