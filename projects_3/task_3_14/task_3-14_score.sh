#!/bin/bash

script_dir=$(dirname -- "${BASH_SOURCE[0]}")
students=${1:-$script_dir/students.txt}

echo "оценки выше 80:"
awk '$2 > 80 { print $0 }' "$students"
echo "оценки ниже 70:"
awk '$2 < 70 { print $0 }' "$students"
echo "первая строка:"
awk 'NR == 1 { print; exit }' "$students"
