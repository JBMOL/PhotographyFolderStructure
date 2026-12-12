import sys
from PyQt5 import QtWidgets
from ui import FolderApp


def main() -> None:
    """Main entry point for the Photography Folder Structure Creator application."""
    app = QtWidgets.QApplication(sys.argv)
    window = FolderApp()
    window.show()
    sys.exit(app.exec_())


if __name__ == "__main__":
    main()