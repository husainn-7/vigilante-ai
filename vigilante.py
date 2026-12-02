import os

from pathlib import Path


def main():

    root = Path(__file__).resolve().parent

    os.chdir(root)

    from dashboard.command_center import CommandCenter

    print("=" * 65)
    print("VIGILANTE AI - UNIFIED COMMAND CENTRE")
    print("=" * 65)

    application = CommandCenter()

    application.run()

    print("\nVigilante command centre closed.")


if __name__ == "__main__":
    main()