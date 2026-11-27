#!/usr/bin/env python3
"""
Tree Structure Generator
Parses a textual folder tree and creates the exact directory/file structure.
Uses PyQt6 for a modern, intuitive graphical interface.
"""

import sys
import os
import re
from pathlib import Path

from PyQt6.QtWidgets import (
    QApplication, QMainWindow, QWidget, QVBoxLayout, QHBoxLayout,
    QLabel, QTextEdit, QLineEdit, QPushButton, QFileDialog, QMessageBox,
    QStatusBar, QFrame
)
from PyQt6.QtCore import Qt, QSize
from PyQt6.QtGui import QFont, QIcon, QPalette, QColor


# ----------------------------------------------------------------------
# Core parsing logic
# ----------------------------------------------------------------------

class TreeParser:
    """Parses a directory tree text representation into a list of actions."""

    @staticmethod
    def parse(text: str):
        """
        Returns:
            (root_name, actions)
            root_name: str – name of the top‑level directory (without trailing /)
            actions: list of (relative_path, is_dir) tuples
        """
        lines = text.splitlines()
        root_name = None
        actions = []

        # Find the root directory (a line ending with '/' and no tree connector)
        for line in lines:
            stripped = line.strip()
            if stripped.endswith('/') and '├──' not in stripped and '└──' not in stripped:
                root_name = stripped.rstrip('/')
                break

        if not root_name:
            raise ValueError("Could not find the root directory (it must end with '/').")

        # Process lines that contain a tree connector
        connector_pattern = re.compile(r'(?P<prefix>.*?)(?P<conn>├── |└── )(?P<name>.+)')
        depth_stack = [root_name]   # stack of directory names by depth

        for line in lines:
            line_stripped = line.rstrip()
            match = connector_pattern.search(line_stripped)
            if not match:
                continue

            prefix = match.group('prefix')
            name = match.group('name').strip()

            # Determine depth from the prefix length (each indentation level is 4 characters)
            depth = len(prefix) // 4 + 1

            # Ensure the depth stack is long enough; truncate to the new depth
            if depth >= len(depth_stack):
                depth_stack.append(name.rstrip('/'))
            else:
                depth_stack[depth] = name.rstrip('/')
                # Remove any deeper entries
                del depth_stack[depth + 1:]

            # Build relative path
            rel_path = os.path.join(*depth_stack[:depth+1])
            is_dir = name.endswith('/')
            actions.append((rel_path, is_dir))

        return root_name, actions


# ----------------------------------------------------------------------
# Main Window
# ----------------------------------------------------------------------

class MainWindow(QMainWindow):
    """GUI application for generating the folder structure."""

    def __init__(self):
        super().__init__()
        self.setWindowTitle("Folder Tree Generator")
        self.setMinimumSize(750, 650)

        # Central widget & main layout
        central_widget = QWidget()
        self.setCentralWidget(central_widget)
        main_layout = QVBoxLayout(central_widget)
        main_layout.setSpacing(15)
        main_layout.setContentsMargins(25, 25, 25, 25)

        # ---- Header ----
        header = QLabel("Structure Maker")
        header.setAlignment(Qt.AlignmentFlag.AlignCenter)
        header.setStyleSheet("font-size: 30px; font-weight: bold; color: #0bdd5c;")
        main_layout.addWidget(header)

        # ---- Text input area ----
        self.text_edit = QTextEdit()
        self.text_edit.setPlaceholderText(
            "Paste your structure here...\n\nExample:\n"
            "MyProject/\n"
            "├── src/\n"
            "│   ├── main.py\n"
            "│   └── utils/\n"
            "│       ├── helper.py\n"
            "│       └── constants.py\n"
            "└── README.md"
        )
        mono_font = QFont("Courier New", 11)
        mono_font.setStyleHint(QFont.StyleHint.Monospace)
        self.text_edit.setFont(mono_font)
        self.text_edit.setStyleSheet("""
            QTextEdit {
                border: 2px solid #bdc3c7;
                border-radius: 8px;
                padding: 10px;
                background-color: #f9f9f9;
            }
        """)
        main_layout.addWidget(self.text_edit, stretch=1)

        # ---- Destination selection ----
        dest_layout = QHBoxLayout()
        dest_label = QLabel("Destination:")
        dest_label.setStyleSheet("font-weight: bold; color: #2c3e50;")
        self.dest_line = QLineEdit()
        self.dest_line.setReadOnly(True)
        self.dest_line.setPlaceholderText("Choose where to create the structure...")
        self.dest_line.setStyleSheet("""
            QLineEdit {
                border: 2px solid #bdc3c7;
                border-radius: 6px;
                padding: 6px;
                background-color: #f9f9f9;
            }
        """)
        browse_btn = QPushButton("Browse...")
        browse_btn.setStyleSheet(self._button_style("#3498db", "#2980b9"))
        browse_btn.clicked.connect(self._browse_directory)

        dest_layout.addWidget(dest_label)
        dest_layout.addWidget(self.dest_line, stretch=1)
        dest_layout.addWidget(browse_btn)
        main_layout.addLayout(dest_layout)

        # ---- Generate button ----
        self.generate_btn = QPushButton("Generate Structure")
        self.generate_btn.setMinimumHeight(45)
        self.generate_btn.setStyleSheet(self._button_style("#1b47d6", "#1e40d8"))
        self.generate_btn.clicked.connect(self._generate)
        main_layout.addWidget(self.generate_btn)

        # ---- Status bar ----
        self.status_bar = QStatusBar()
        self.status_bar.setStyleSheet("color: #555; font-size: 12px;")
        self.setStatusBar(self.status_bar)

        # Apply a soft background color to the window
        self.setStyleSheet("QMainWindow { background-color: #ecf0f1; }")

    # ------------------------------------------------------------------
    # Helper: button styling
    # ------------------------------------------------------------------
    def _button_style(self, normal_color, hover_color):
        return f"""
            QPushButton {{
                background-color: {normal_color};
                color: white;
                border: none;
                border-radius: 8px;
                padding: 8px 16px;
                font-weight: bold;
                font-size: 14px;
            }}
            QPushButton:hover {{
                background-color: {hover_color};
            }}
            QPushButton:pressed {{
                background-color: {normal_color};
            }}
        """

    # ------------------------------------------------------------------
    # Slot: choose destination directory
    # ------------------------------------------------------------------
    def _browse_directory(self):
        directory = QFileDialog.getExistingDirectory(self, "Select Destination Folder")
        if directory:
            self.dest_line.setText(directory)
            self.status_bar.showMessage(f"Selected: {directory}", 3000)

    # ------------------------------------------------------------------
    # Slot: generate the structure
    # ------------------------------------------------------------------
    def _generate(self):
        # Validate input
        tree_text = self.text_edit.toPlainText().strip()
        if not tree_text:
            QMessageBox.warning(self, "Empty Input", "Please paste a folder tree structure.")
            return

        dest_dir = self.dest_line.text().strip()
        if not dest_dir:
            QMessageBox.warning(self, "No Destination", "Please select a destination folder.")
            return

        if not os.path.isdir(dest_dir):
            QMessageBox.critical(self, "Invalid Destination", "The selected path is not a valid directory.")
            return

        # Parse the tree
        try:
            root_name, actions = TreeParser.parse(tree_text)
        except Exception as e:
            QMessageBox.critical(self, "Parsing Error", f"Could not parse the tree:\n{e}")
            return

        # Ask for confirmation
        reply = QMessageBox.question(
            self,
            "Confirm Generation",
            f"Create the structure under:\n{dest_dir}/{root_name}\n\nProceed?",
            QMessageBox.StandardButton.Yes | QMessageBox.StandardButton.No,
            QMessageBox.StandardButton.No
        )
        if reply != QMessageBox.StandardButton.Yes:
            return

        # Create root directory
        root_path = Path(dest_dir) / root_name
        try:
            root_path.mkdir(parents=True, exist_ok=True)
        except Exception as e:
            QMessageBox.critical(self, "Error", f"Failed to create root directory:\n{e}")
            return

        # Process all actions
        errors = []
        created_dirs = 0
        created_files = 0
        for rel_path, is_dir in actions:
            full_path = root_path / rel_path
            try:
                if is_dir:
                    full_path.mkdir(parents=True, exist_ok=True)
                    created_dirs += 1
                else:
                    full_path.parent.mkdir(parents=True, exist_ok=True)
                    full_path.touch(exist_ok=True)
                    created_files += 1
            except Exception as e:
                errors.append(f"{rel_path}: {e}")

        # Report
        if errors:
            QMessageBox.warning(
                self,
                "Generation Completed with Errors",
                f"Created: {created_dirs} folders, {created_files} files.\n\n"
                f"Errors ({len(errors)}):\n" + "\n".join(errors)
            )
        else:
            QMessageBox.information(
                self,
                "Success",
                f"Structure created successfully!\n"
                f"Folders: {created_dirs}\n"
                f"Files: {created_files}\n"
                f"Location: {root_path}"
            )
            self.status_bar.showMessage("Generation finished.", 5000)


# ----------------------------------------------------------------------
# Entry point
# ----------------------------------------------------------------------
def main():
    app = QApplication(sys.argv)
    app.setStyle("Fusion")  # Modern look across platforms

    # Optional: set a subtle palette for a more professional feel
    palette = QPalette()
    palette.setColor(QPalette.ColorRole.Window, QColor("#ecf0f1"))
    palette.setColor(QPalette.ColorRole.Base, QColor("#ffffff"))
    app.setPalette(palette)

    window = MainWindow()
    window.show()
    sys.exit(app.exec())


if __name__ == "__main__":
    main()