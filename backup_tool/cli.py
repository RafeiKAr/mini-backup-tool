
"""
CLI entry point for the Mini Backup Tool.

Provides the following commands:
- backup
- restore
- read
"""

import argparse
import os
import sys
import logging
import shutil
import datetime
import glob


def backup_file(filename):

    try:
        datei_name = os.path.basename(filename)
        backup_name = f"{datei_name}_bak"

        # Backup-Ordner
        backup_ordner = "./backup"

        if not os.path.exists(backup_ordner):
            os.mkdir(backup_ordner)
            logging.debug(f"\t\t Der Ordner {backup_ordner} ist erstellt!\n")

        files = glob.glob(backup_ordner + '/*_bak')
        logging.debug(f"\t\t Die Datei als Backup: {None if not files else files}\n")

        for f in files:
            os.remove(f)

        files = glob.glob(backup_ordner + '/*_bak')
        logging.debug(f"\t\t 'NOCH' Die Datei als Backup: {None if not files else files}\n")

        try:
            backup_ziel = os.path.join(backup_ordner, backup_name)

            shutil.copy(filename, backup_ziel)

            try:
                zeitstempel = datetime.datetime.now().strftime("am %d.%m.%Y um %H:%M:%S Uhr")
                # unterschrift = f"am {zeitstempel}"
                with open(backup_ziel, "r", encoding="utf-8") as data:
                    lines = data.readlines()
                    if lines:
                        lines = lines[:-1]
                        lines.append(f"\t###\tDieses Backup wurde '{zeitstempel}' erstellt! \t###\t\n")
                with open(backup_ziel, "w", encoding="utf-8") as data:
                    data.writelines(lines)

            except Exception as e:
                logging.error(f"Fehler bei der Unterschrift in Backup: {e}")
                sys.exit(2)

            logging.info(f"Backup von '{filename}' als '{backup_name}' wurde erstellt.\n")

        except Exception as e:
            logging.error(f"Fehler beim Copy als Backup: {e}\n")
            sys.exit(2)

    except Exception as e:
        logging.error(f"Fehler beim Backup: {e}")
        sys.exit(2)


def restore_file(filename):

    try:
        back_ordner = "./backup"
        files = glob.glob(back_ordner+'/*_bak')
        if not os.path.exists(back_ordner) or not files:
            logging.error(f"Es gibt noch keine Backup-Datei!\n")
            sys.exit(1)

        back_data = glob.glob(back_ordner + "/*_bak")
        back_data = back_data[0]
        logging.debug(f"\t\tDie Datei als Backup zum Restore: {back_data}\n")
        shutil.copy(back_data, filename)

        try:
            zeitstempel = datetime.datetime.now().strftime("am %d.%m.%Y um %H:%M:%S Uhr")
            # unterschrift = f"am {zeitstempel}"
            with open(filename, "r", encoding="utf-8") as data:
                lines = data.readlines()
                if lines:
                    lines = lines[:-1]
                    lines.append(f"\t###\t Die Restore wurde '{zeitstempel}' erstellt! \t###\t\n")
            with open(filename, "w", encoding="utf-8") as data:
                data.writelines(lines)
                logging.debug(f"\t\tDie Unterschrift vom Restore wurde erfolgreich erledigt!\n")

        except Exception as e:
            logging.error(f"Fehler bei der Unterschrift in Restore: {e}")
            sys.exit(2)

        logging.info(f"Restore von '{back_data}' wiederherstellt!\n")

    except Exception as e:
        logging.error(f"Fehler beim Restore: {e}")
        sys.exit(2)


def read_file(filename):

    try:
        with open(filename, "r", encoding="utf-8") as f:
            for l in f:
                print(l)
        logging.debug(f"\t\t Alle Zeilen von '{filename}' wurde geschrieben!\n")

    except Exception as e:
        logging.error(f"Fehler beim Einlesen: {e}")


def main():

    parser = argparse.ArgumentParser(
        description="\tBackup-Tool durch CLI"
    )

    subparsers = parser.add_subparsers(dest="command", required=True)

    # Backup subcommand
    backup_parser = subparsers.add_parser("backup", help="Erstelle ein Backup")
    backup_parser.add_argument("file", help="Datei zum Sichern")
    backup_parser.add_argument(
        "--log-level",
        default="INFO",
        choices=["DEBUG", "INFO", "WARNING", "ERROR", "CRITICAL"]
    )

    # Restore subcommand
    restore_parser = subparsers.add_parser("restore", help="Stellt ein Backup her")
    restore_parser.add_argument("file", help="Datei zum Wiederherstellen")
    restore_parser.add_argument(
        "--log-level",
        default="INFO",
        choices=["DEBUG", "INFO", "WARNING", "ERROR", "CRITICAL"]
    )
    # Read Subcommand
    read_parser = subparsers.add_parser("read", help="Einlesen der Datei")
    read_parser.add_argument("file", help="Datei zum Einlesen")
    read_parser.add_argument(
        "--log-level",
        default="INFO",
        choices=["DEBUG", "INFO", "WARNING", "ERROR", "CRITICAL"]
    )

    args = parser.parse_args()

    logging.basicConfig(
        level=getattr(logging, args.log_level),
        format="%(levelname)s: %(message)s"
    )
    print("\n")
    logging.debug(f"\t\t Der Parser hat alle Args eingelesen:\n{args}\n")

    if args.command == "backup":
        backup_file(args.file)

    elif args.command == "restore":
        restore_file(args.file)

    else:
        read_file(args.file)

    print("\n")
    logging.info(f"Die Aufgabe '{args.command}' erfolgreich erledigt!\n")

if __name__ == "__main__":

    main()