#!/bin/bash
# Installe le Gestionnaire de Commandes sous Linux (Mint, Ubuntu, Debian)
# et crée un raccourci dans le menu et sur le Bureau.
set -e
cd "$(dirname "$(readlink -f "$0")")"
DIR="$(pwd)"

if ! python3 -c 'import tkinter, ensurepip' 2>/dev/null; then
    echo "Installation des paquets nécessaires (mot de passe demandé)..."
    sudo apt install -y python3-tk python3-venv
fi

python3 -m venv --system-site-packages .venv
.venv/bin/pip install -q -r requirements.txt
chmod +x lancer_programme.sh

RACCOURCI="[Desktop Entry]
Type=Application
Name=Gestionnaire de Commandes
Comment=Gestion des commandes clients
Exec=$DIR/lancer_programme.sh
Path=$DIR
Icon=accessories-text-editor
Terminal=false
Categories=Office;"

mkdir -p ~/.local/share/applications
echo "$RACCOURCI" > ~/.local/share/applications/gestionnaire-commandes.desktop

BUREAU="$(xdg-user-dir DESKTOP 2>/dev/null || echo "$HOME/Desktop")"
mkdir -p "$BUREAU"
echo "$RACCOURCI" > "$BUREAU/gestionnaire-commandes.desktop"
chmod +x "$BUREAU/gestionnaire-commandes.desktop"
gio set "$BUREAU/gestionnaire-commandes.desktop" metadata::trusted true 2>/dev/null || true

echo "Installation terminée : raccourci « Gestionnaire de Commandes » créé sur le Bureau et dans le menu."