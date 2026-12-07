#!/bin/bash

# Ins Verzeichnis des Skripts wechseln (falls es von woanders aufgerufen wird)
cd "$(dirname "$0")" || exit 1

# Prüfen, ob es überhaupt ungespeicherte Änderungen oder neue Dateien gibt
if [ -z "$(git status --porcelain)" ]; then
  echo "Keine neuen Änderungen vorhanden – nichts zu tun."
  exit 0
fi

# Commit-Nachricht festlegen: Entweder das übergebene Argument oder ein Standardtext mit Datum
MSG="${1:-Update: Hardware-Mod ($(date +'%Y-%m-%d %H:%M'))}"

echo "Füge neue und geänderte Dateien hinzu..."
git add .

echo "Erstelle Commit: '$MSG'"
git commit -m "$MSG"

echo "Lade Änderungen zu GitHub hoch..."
git push origin main
