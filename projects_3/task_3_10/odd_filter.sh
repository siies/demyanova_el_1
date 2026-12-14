#!/bin/bash

for number in {1..20}; do
    if [ "$number" -eq 15 ]; then
        break
    fi
    if [ "$((number % 2))" -eq 0 ]; then
        continue
    fi
    echo "$number"
done
