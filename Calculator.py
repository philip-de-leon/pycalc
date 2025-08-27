import sys

from PySide6.QtWidgets import (QApplication, QMainWindow, QLineEdit, QVBoxLayout,
                               QWidget, QHBoxLayout, QPushButton, QGridLayout)

prev_calc = []


class CalculatorWindow(QMainWindow):
    def __init__(self):
        super().__init__()
        self.setup_ui()
        # self.connect_signals()

    def setup_ui(self):
        self.setWindowTitle("Calculator")
        calc_input = QLineEdit()
        calc_input.setFixedHeight(50)
        # prev_calc_lyt = QVBoxLayout()

        calculator_lyt = QVBoxLayout()
        button_lyt = QHBoxLayout()
        calculator_lyt.setSpacing(0)
        calculator_lyt.setContentsMargins(0,0,0,0)

        digit_button_lyt = QGridLayout()
        digit_button_lyt.setSpacing(0)
        digit_button_lyt.setContentsMargins(0, 0, 0, 0)

        special_button_lyt = QHBoxLayout()
        special_button_lyt.setSpacing(0)
        special_button_lyt.setContentsMargins(0, 0, 0, 0)

        num_button_lyt = QVBoxLayout()
        num_button_lyt.setSpacing(0)
        num_button_lyt.setContentsMargins(0, 0, 0, 0)

        opr_button_lyt = QVBoxLayout()
        opr_button_lyt.setSpacing(0)
        opr_button_lyt.setContentsMargins(0, 0, 0, 0)

        num_button_lyt.addLayout(digit_button_lyt)
        num_button_lyt.addLayout(special_button_lyt)
        button_lyt.addLayout(num_button_lyt)
        button_lyt.addLayout(opr_button_lyt)
        button_lyt.setSpacing(0)

        button_lyt.setContentsMargins(0, 0, 0, 0)

        prev_calc_lyt = QVBoxLayout()
        prev_calc_lyt.setSpacing(0)
        prev_calc_lyt.setContentsMargins(0, 0, 0, 0)

        input_display_lyt = QVBoxLayout()
        input_display_lyt.addLayout(prev_calc_lyt)
        input_display_lyt.addWidget(calc_input)
        input_display_lyt.setSpacing(0)
        input_display_lyt.setContentsMargins(0, 0, 0, 0)

        # Create button widgets
        special_buttons = ["0", ".", "ans"]
        operator_buttons = ["+", "-", "*", "/"]

        i = 0
        for row in range(2, -1, -1):
            for col in range(0, 3):
                i += 1
                number_button = QPushButton(str(i))
                digit_button_lyt.addWidget(number_button, row, col)

        for _ in operator_buttons:
            operator_button = QPushButton(str(_))
            operator_button.setObjectName("opr-button")
            opr_button_lyt.addWidget(operator_button)

        for _ in special_buttons:
            special_button = QPushButton(str(_))
            if str(_) == "ans":
                special_button.setObjectName("opr-button")
            special_button_lyt.addWidget(special_button)


        calculator_container = QWidget()

        calculator_lyt.addLayout(input_display_lyt)
        calculator_lyt.addLayout(button_lyt)

        calculator_container.setLayout(calculator_lyt)

        self.setCentralWidget(calculator_container)



app = QApplication(sys.argv)

# Load QSS from file
with open("style.qss", "r") as f:
    app.setStyleSheet(f.read())

window = CalculatorWindow()
window.show()
app.exec()