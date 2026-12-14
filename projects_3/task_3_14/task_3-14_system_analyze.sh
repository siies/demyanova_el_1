#!/bin/bash

set -o pipefail
LC_ALL=C df -hP | awk '
    NR > 1 {
        print $1, $5
        percent = $5
        sub(/%$/, "", percent)
        if (percent + 0 > 90) {
            printf "Предупреждение: %s заполнена на %s\n", $1, $5 > "/dev/stderr"
        }
    }
'
