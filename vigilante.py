import os
import ctypes

from pathlib import Path


def enable_high_dpi():

    if os.name == "nt":

        try:
            ctypes.windll.shcore.SetProcessDpiAwareness(2)

        except (AttributeError, OSError):

            try:
                ctypes.windll.user32.SetProcessDPIAware()

            except (AttributeError, OSError):
                pass


def main():

    enable_high_dpi()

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