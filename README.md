

## Mini Backup Tool

Ein einfaches CLI-Backup-Tool in Python mit Subcommands.

## Features

- Backup einer Datei
- Restore einer Datei
- Dateiinhalt anzeigen
- Logging mit einstellbarem Log-Level
- Automatische Zeitstempel im Backup

## Installation

# Repository klonen:
git clone https:/github.com/RafeiKAr/mini-backup-tool.git
cd mini-backup-tool

# Backup erstellen:
python -m backup_tool.cli backup logo.txt

# Restore durchführen
python -m backup_tool.cli restore logo.txt

# Datei lesen
python -m backup_tool.cli read logo.txt

# Set log-level
python -m backup_tool.cli backup logo.txt --log-level DEBUG

# Available log levels:
DEBUG
INFO
WARNING
ERROR
CRITICAL