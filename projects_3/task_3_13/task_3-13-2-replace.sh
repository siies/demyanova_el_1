#!/bin/bash

script_dir=$(dirname -- "${BASH_SOURCE[0]}")
sed -i $'s/ /\t/g' -- "${1:-$script_dir/sequences.txt}"
