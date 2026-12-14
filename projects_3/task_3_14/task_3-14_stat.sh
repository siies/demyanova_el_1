#!/bin/bash

script_dir=$(dirname -- "${BASH_SOURCE[0]}")

LC_ALL=C awk '
    NR == 1 { max = $2 }
    {
        sum += $2
        if ($2 > max) max = $2
    }
    END {
        print "Сумма:", sum + 0
        if (NR > 0) {
            printf "Средняя: %.2f\n", sum / NR
            print "Максимум:", max
        }
    }
' "${1:-$script_dir/students.txt}"
