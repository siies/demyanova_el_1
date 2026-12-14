#!/bin/bash

set -o pipefail
user_name=${USER:-$(id -un)}
# Имя пользователя должно совпасть с первым полем целиком.
grep -F -- "$user_name:" /etc/passwd | awk -F: -v user="$user_name" '$1 == user'
