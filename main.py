import sys
from PyQt5 import QtWidgets
from ui import FolderApp


def main():
    app = QtWidgets.QApplication(sys.argv)
    window = FolderApp()
    window.show()
    sys.exit(app.exec_())


if __name__ == "__main__":
    main()