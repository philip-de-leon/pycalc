import sys

from PySide6.QtWidgets import (
    QApplication,
    QMainWindow,
    QLineEdit,
    QLabel,
    QVBoxLayout,
    QWidget, QHBoxLayout, QPushButton
)

class CalculatorWindow(QMainWindow):
    def __init__(self):
        super().__init__()

        # Setting window details
        self.setWindowTitle("Calculator")

        # Initializing widgets
        self.output = QLabel()  # Calculator Output
        self.input = QLineEdit()    # Calculator Input
        self.input.textChanged.connect(self.output.setText) # Allow input to show on the output

        # Button widgets
        button_layout = QHBoxLayout()
        for num in range(9):
            self.number_button = QPushButton(str(num))
            button_layout.addWidget(self.number_button)
        button_container = QWidget()

        # Layouts

        # Setting Input/Output Containers
        io_layout = QVBoxLayout()
        widget_containers = QVBoxLayout()
        io_layout.addWidget(self.output)
        io_layout.addWidget(self.input)

        io_container = QWidget()

        widget_containers.addWidget(io_container)
        widget_containers.addWidget(button_container)


        io_container.setLayout(widget_containers)

        self.setCentralWidget(io_container)

app = QApplication(sys.argv)
window = CalculatorWindow()
window.show()
app.exec()