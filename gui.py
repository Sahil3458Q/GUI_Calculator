import PySide6.QtWidgets as p 
import sys,Calculate
import threading ,queue

app = p.QApplication(sys.argv)

window = p.QWidget()
window.resize(400,300)

layout = p.QVBoxLayout()

l1 = p.QHBoxLayout()
b1 = p.QPushButton("1")
l1.addWidget(b1)
b2 = p.QPushButton("2")
l1.addWidget(b2)
b3 = p.QPushButton("3")
l1.addWidget(b3)
b13 = p.QPushButton("+")
l1.addWidget(b13)


l2 = p.QHBoxLayout()
b4 = p.QPushButton("4")
l2.addWidget(b4)
b5 = p.QPushButton("5")
l2.addWidget(b5)
b6 = p.QPushButton("6")
l2.addWidget(b6)
b14 = p.QPushButton("-")
l2.addWidget(b14)

l3 = p.QHBoxLayout()
b7 = p.QPushButton("7")
l3.addWidget(b7)
b8 = p.QPushButton("8")
l3.addWidget(b8)
b9 = p.QPushButton("9")
l3.addWidget(b9)
b15 = p.QPushButton("*")
l3.addWidget(b15)

l4  = p.QHBoxLayout()
b10 = p.QPushButton(".")
l4.addWidget(b10)
b11 = p.QPushButton("0")
l4.addWidget(b11)
b12 = p.QPushButton("=")
l4.addWidget(b12)
b16 = p.QPushButton("/")
l4.addWidget(b16)
 

eq = p.QLabel("")
answer = p.QLabel("==> ")

layout.addWidget(eq)
layout.addWidget(answer)
layout.addLayout(l1)
layout.addLayout(l2)
layout.addLayout(l3)
layout.addLayout(l4)

window.setLayout(layout)


def click(button):
    eq.setText(eq.text() + button.text())


# Threading
neq = queue.Queue()

def get_eq():
    neq.put(eq.text())

def solve():
    answer.setText("==> "+str(Calculate.calculate(neq.get())))

buttons = [
    b1, b2, b3,
    b4, b5, b6,
    b7, b8, b9,
    b10, b11,
    b13, b14, b15, b16
]

for button in buttons:
    button.clicked.connect(lambda checked=False, b=button:click(b))

b12.clicked.connect(solve)

window.show()
sys.exit(app.exec())

