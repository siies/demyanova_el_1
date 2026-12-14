#!/bin/bash

script_dir=$(dirname -- "${BASH_SOURCE[0]}")
data=${1:-$script_dir/data.csv}

echo "названия товаров:"
awk -F, '{ print $2 }' "$data"
echo "товары дороже 20:"
awk -F, '$3 > 20 { print $2, $3 }' "$data"
awk -F, '{ sum += $3 } END { print "общая стоимость:", sum + 0 }' "$data"
