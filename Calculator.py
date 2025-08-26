import sys

from PySide6.QtWidgets import (
    QApplication,
    QMainWindow,
    QLineEdit,
    QLabel,
    QVBoxLayout,
    QWidget, QHBoxLayout, QPushButton, QGridLayout
)

class CalculatorWindow(QMainWindow):
    def __init__(self):
        super().__init__()

        # Setting window details
        self.setWindowTitle("Calculator")

        # Setting Layouts
        layout1 = QVBoxLayout()
        layout2 = QVBoxLayout()
        prev_calc_layout = QVBoxLayout()
        special_button_layout = QHBoxLayout()
        layout4 = QGridLayout()

        # test previous calc layouts
        self.first_calculation = QLabel("First Calculation")
        self.second_calculation = QLabel("Second Calculation")
        self.third_calculation = QLabel("Third Calculation")
        self.fourth_calculation = QLabel("Fourth Calculation")
        prev_calc = [self.first_calculation, self.second_calculation, self.third_calculation, self.fourth_calculation]
        for calc in reversed(prev_calc):
            prev_calc_layout.addWidget(calc)

        history_container = QWidget()
        history_container.setLayout(prev_calc_layout)



        # Initializing widgets

        self.output = QLabel()
        self.input = QLineEdit()
        self.input.textChanged.connect(self.output.setText)
        layout2.addWidget(self.output)
        layout2.addWidget(self.input)

        io_container = QWidget()
        io_container.setLayout(layout2)

        # Button widgets
        i = 0
        for row in range(2, -1, -1):
            for col in range(0, 3):
                i += 1
                self.number_button = QPushButton(str(i))
                layout4.addWidget(self.number_button, row, col)

        special_buttons = ["0", ".", "ans"]
        operator_buttons = ["+", "-", "*", "/"]

        for _ in special_buttons:
            self.special_button = QPushButton(str(_))
            special_button_layout.addWidget(self.special_button)

        special_buttons_container = QWidget()
        special_buttons_container.setLayout(special_button_layout)

        button_container = QWidget()
        button_container.setLayout(layout4)
        layout1.addWidget(history_container)
        layout1.addWidget(io_container)
        layout1.addWidget(button_container)
        layout1.addWidget(special_buttons_container)
        calculator_container = QWidget()
        calculator_container.setLayout(layout1)

        self.setCentralWidget(calculator_container)


app = QApplication(sys.argv)
window = CalculatorWindow()
window.show()
app.exec()