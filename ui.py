from PyQt5 import QtWidgets, QtCore
from PyQt5.QtWidgets import QFileDialog
from PyQt5.QtCore import QTimer

from constants import DEFAULT_PATH, get_last_used_path, save_last_used_path
from folder_logic import (
    create_folder_structure,
    InvalidDirectoryError,
    PermissionError as FolderPermissionError,
    FolderCreationError,
    validate_date,
)


class FolderApp(QtWidgets.QWidget):
    """Main application window for folder structure creation."""
    
    def __init__(self) -> None:
        """Initialize the folder creation application."""
        super().__init__()

        self.setWindowTitle("Photography Folder Structure Creator")
        self.setMinimumSize(600, 100)

        # Timer for clearing status message after 10 seconds
        self.status_timer = QTimer()
        self.status_timer.timeout.connect(self.clear_status)

        layout = QtWidgets.QGridLayout(self)

        # Base directory selection
        layout.addWidget(QtWidgets.QLabel("Base directory:"), 0, 0)

        # Get last used path
        last_path = get_last_used_path()
        
        self.directory_var = QtWidgets.QLineEdit(str(last_path))
        self.directory_var.setReadOnly(True)
        self.directory_var.setPlaceholderText("Select the base directory...")
        layout.addWidget(self.directory_var, 0, 1, 1, 2)

        self.btn_directory = QtWidgets.QPushButton("Browse")
        self.btn_directory.clicked.connect(self.select_directory)
        layout.addWidget(self.btn_directory, 0, 3)

        # Date selection
        layout.addWidget(QtWidgets.QLabel("Select the date:"), 1, 0)

        self.date_selector = QtWidgets.QDateEdit()
        self.date_selector.setCalendarPopup(True)
        self.date_selector.setDate(QtCore.QDate.currentDate())
        layout.addWidget(self.date_selector, 1, 1, 1, 2)

        # Create folders button
        self.btn_create_folders = QtWidgets.QPushButton("Create Folders")
        self.btn_create_folders.clicked.connect(self.create_folders)
        layout.addWidget(self.btn_create_folders, 1, 3)

        # Status label
        self.status_label = QtWidgets.QLabel("")
        layout.addWidget(self.status_label, 2, 0, 1, 4)

    def set_status(self, message: str, is_error: bool = False, auto_clear: bool = False) -> None:
        """
        Set the status label message with color coding.
        
        Args:
            message: The message to display.
            is_error: If True, display in red; otherwise display in green.
            auto_clear: If True, clear the message after 10 seconds.
        """
        # Stop any existing timer
        self.status_timer.stop()
        
        color = "red" if is_error else "green"
        self.status_label.setStyleSheet(f"color: {color};")
        self.status_label.setText(message)
        
        # Set timer to clear message after 10 seconds (10000 milliseconds)
        if auto_clear:
            self.status_timer.start(10000)

    def clear_status(self) -> None:
        """Clear the status label message."""
        self.status_label.clear()
        self.status_timer.stop()

    def select_directory(self) -> None:
        """Open a file dialog to select the base directory."""
        current_path = self.directory_var.text() or str(DEFAULT_PATH)
        path = QFileDialog.getExistingDirectory(
            self,
            "Select Base Folder",
            current_path
        )

        if path:
            self.directory_var.setText(path)
            save_last_used_path(path)
            self.status_label.clear()

    def validate_inputs(self) -> bool:
        """
        Validate that all required inputs are provided and valid.
        
        Returns:
            True if all inputs are valid, False otherwise.
        """
        base_path = self.directory_var.text().strip()

        if not base_path:
            self.set_status("Error: Please select a base directory.", is_error=True)
            return False

        selected_date = self.date_selector.date().toPyDate()
        
        try:
            validate_date(selected_date)
        except ValueError as e:
            self.set_status(f"Error: {e}", is_error=True)
            return False

        return True

    def create_folders(self) -> None:
        """Create the folder structure based on selected directory and date."""
        if not self.validate_inputs():
            return

        base_path = self.directory_var.text().strip()
        date = self.date_selector.date().toPyDate()

        try:
            day_path = create_folder_structure(base_path, date)
            save_last_used_path(base_path)
            self.set_status(
                f"Success: Folders created in {day_path}",
                is_error=False,
                auto_clear=True
            )
        except InvalidDirectoryError as e:
            self.set_status(f"Error: {e}", is_error=True)
        except FolderPermissionError as e:
            self.set_status(f"Error: {e}", is_error=True)
        except FolderCreationError as e:
            self.set_status(f"Error: {e}", is_error=True)
        except Exception as e:
            self.set_status(
                f"Unexpected error: {str(e)}",
                is_error=True
            )