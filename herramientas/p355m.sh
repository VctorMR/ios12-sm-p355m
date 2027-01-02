#!/bin/bash
# p355m.sh ORDEN ... : Linux. Pone platform-tools de Google al lado si no hay fastboot (pregunta antes) y llama a p355m.py
set -e; cd "$(dirname "$0")"
command -v python3 >/dev/null || { echo "ALTO: falta python3 (sudo apt install python3)"; exit 1; }
if ! command -v fastboot >/dev/null && [ ! -x platform-tools/fastboot ] && [ "$1" != paquete ]; then
  read -r -p "Falta fastboot. Bajo platform-tools de Google (dl.google.com)? [s/N] " r; [ "$r" = s ] || exit 1
  t=$(mktemp -d); trap 'rm -rf "$t"' EXIT
  curl -fL --proto '=https' -o "$t/pt.zip" https://dl.google.com/android/repository/platform-tools-latest-linux.zip
  python3 -I -m zipfile -e "$t/pt.zip" "$t/x"; mkdir -p platform-tools; cp -r "$t/x/platform-tools/." platform-tools/; chmod +x platform-tools/fastboot
fi
python3 p355m.py "$@" && exit 0; r=$?
[ "$r" = 1 ] && [ ! -w /dev/bus/usb ] && [ "$(id -u)" != 0 ] && echo "Si la tablet no aparece: falta la regla de USB, mira LEEME.md"
exit $r
