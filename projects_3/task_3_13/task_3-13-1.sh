#!/bin/bash

script_dir=$(dirname -- "${BASH_SOURCE[0]}")
sed -i 's|/var/lib/mysql/data|/mnt/ssd/mysql|g' -- "${1:-$script_dir/settings.php}"
