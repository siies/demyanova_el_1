#!/bin/bash

file_path=${1:-./system.log}
error_code=${2:-1}

if [ -f "$file_path" ]; then
    echo "Лог-файл найден."
else
    echo "Ошибка: файл не существует."
fi

case "$error_code" in
    0) echo "Статус: Ошибок нет." ;;
    1) echo "Статус: Критическая ошибка!" ;;
    *) echo "Статус: Неизвестный код." ;;
esac
