#!/bin/bash

script_dir=$(dirname -- "${BASH_SOURCE[0]}")
students=${1:-$script_dir/students.txt}

echo "имена:"
awk '{ print $1 }' "$students"
echo "оценки:"
awk '{ print $2 }' "$students"
echo "номер строки и имя:"
awk '{ print NR, $1 }' "$students"
