from PyQt5 import QtWidgets, QtCore
from PyQt5.QtWidgets import QFileDialog

from constants import DEFAULT_PATH
from folder_logic import create_folder_structure


class FolderApp(QtWidgets.QWidget):
    def __init__(self):
        super().__init__()

        self.setWindowTitle("Folder Creator")
        self.setMinimumSize(600, 100)

        layout = QtWidgets.QGridLayout(self)

        layout.addWidget(QtWidgets.QLabel("Base directory:"), 0, 0)

        self.directory_var = QtWidgets.QLineEdit(str(DEFAULT_PATH))
        self.directory_var.setReadOnly(True)
        self.directory_var.setPlaceholderText("Select the base directory...")
        layout.addWidget(self.directory_var, 0, 1, 1, 2)

        self.btn_directory = QtWidgets.QPushButton("Path")
        self.btn_directory.clicked.connect(self.select_directory)
        layout.addWidget(self.btn_directory, 0, 3)

        layout.addWidget(QtWidgets.QLabel("Select the date:"), 1, 0)

        self.date_selector = QtWidgets.QDateEdit()
        self.date_selector.setCalendarPopup(True)
        self.date_selector.setDate(QtCore.QDate.currentDate())
        layout.addWidget(self.date_selector, 1, 1, 1, 2)

        self.btn_create_folders = QtWidgets.QPushButton("Create Folders")
        self.btn_create_folders.clicked.connect(self.create_folders)
        layout.addWidget(self.btn_create_folders, 1, 3)

        self.status_label = QtWidgets.QLabel("")
        layout.addWidget(self.status_label, 2, 0, 1, 4)

    def set_status(self, message, is_error=False):
        color = "red" if is_error else "green"
        self.status_label.setStyleSheet(f"color: {color};")
        self.status_label.setText(message)

    def select_directory(self):
        current_path = self.directory_var.text() or str(DEFAULT_PATH)
        path = QFileDialog.getExistingDirectory(self, "Select Folder", current_path)

        if path:
            self.directory_var.setText(path)
            self.status_label.clear()

    def create_folders(self):
        base_path = self.directory_var.text().strip()
        date = self.date_selector.date().toPyDate()

        if not base_path:
            self.set_status("Error: Please select a base directory.", is_error=True)
            return

        try:
            day_path = create_folder_structure(base_path, date)
            self.set_status(f"Folders created successfully in: {day_path}")
        except Exception as error:
            self.set_status(f"Error: {error}", is_error=True)