#!/bin/bash

check_root() {
    if [ "$EUID" -ne 0 ]; then
        echo "Предупреждение: запустите скрипт от имени суперпользователя." >&2
        exit 1
    fi
}

check_root
