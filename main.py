import sys
from PyQt6.QtWidgets import QApplication, QWidget, QLabel, QVBoxLayout
from PyQt6.QtCore import Qt

def main():
    # 1. Create the application instance
    app = QApplication(sys.argv)

    # 2. Create the main window
    window = QWidget()
    window.setWindowTitle("My First PyQt6 App")
    window.resize(400, 300)

    # 3. Add a layout and a label
    layout = QVBoxLayout()
    label = QLabel("Hello, Windows 11!")
    label.setAlignment(Qt.AlignmentFlag.AlignCenter) # Center the text
    
    layout.addWidget(label)
    window.setLayout(layout)

    # 4. Show the window and start the event loop
    window.show()
    sys.exit(app.exec())

if __name__ == '__main__':
    main()