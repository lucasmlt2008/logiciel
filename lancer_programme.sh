#!/bin/bash
# Se placer dans le dossier du programme, quel que soit l'endroit d'où on le lance
cd "$(dirname "$(readlink -f "$0")")" || exit 1
if [ -x .venv/bin/python ]; then exec .venv/bin/python main.py; else exec python3 main.py; fi
