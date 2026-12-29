import math as m
import tkinter as tk

def add(x,y):
    return x + y
def subtract(x,y):
    return x - y
def mult(x,y):
    return x * y
def divide(x,y):
    if y == 0:
        return "Undefined"
    else:
        return x / y
def sqrt(x):
    if x < 0:
        return str(m.sqrt(x*-1)) + "i"
    else:
        return m.sqrt(x)
def sin(x):
    return m.sin(x)
def cos(x):
    return m.cos(x)
def tan(x):
    return m.tan(x)                
def factorial(x):
    if x < 0 or x != int(x):         
        return "Undefined"
    else:
        return m.factorial(int(x))   
def exponentiate(x,y):
    if x == 0 and y < 0:             
        return "Undefined"
    else:
        return x ** y



twonumoperatorsDict = {"*": mult, "+": add, "/": divide, "-": subtract, "^": exponentiate}
onenumoperatorsDict = {"sin": sin, "cos": cos, "!": factorial, "sqrt": sqrt, "tan": tan}


# ---------- things to remember between clicks ----------

current = ""             # what is being typed right now, as text
first_number = None      # number typed before the operator
saved_operator = None    # operator waiting for a second number
start_new = False        # True after a result, so the next digit starts fresh


def show_result(result):
    global current, start_new
    if isinstance(result, float):
        result = f"{result:.12g}"    # shows 5 instead of 5.0
    current = str(result)
    start_new = True
    label.config(text=current)


def click_handler(value):
    global current, first_number, saved_operator, start_new

    try:
        if value == "C":
            current = ""
            first_number = None
            saved_operator = None
            start_new = False
            label.config(text="0")

        elif value == "=":
            func = twonumoperatorsDict[saved_operator]
            result = func(first_number, float(current))
            saved_operator = None
            show_result(result)

        elif value in onenumoperatorsDict:
            func = onenumoperatorsDict[value]
            show_result(func(float(current)))

        elif value == "-" and current == "":
            # minus before any digits makes a negative number
            current = "-"
            label.config(text=current)

        elif value in twonumoperatorsDict:
            number = float(current)
            if saved_operator is not None:
                # 2 + 3 + works out 2 + 3 first
                func = twonumoperatorsDict[saved_operator]
                number = float(func(first_number, number))
            first_number = number
            saved_operator = value
            current = ""
            start_new = False
            label.config(text=value)

        else:
            # digit or decimal point
            if start_new:
                current = ""
                start_new = False
            current += value
            label.config(text=current)

    except Exception:
        first_number = None
        saved_operator = None
        show_result("Error")



#create main window
root = tk.Tk()
#set title
root.title("Calc For Short")
#set size
root.geometry("400x625")

#display across the top
label = tk.Label(root, text="0", font=("Helvetica", 32), anchor="e")
label.grid(row=0, column=0, columnspan=5, padx=10, pady=20, sticky="ew")


def make_button(text, row, column, columnspan=1):
    button = tk.Button(root, text=text, font=("Helvetica", 18), width=1,
                       command=lambda: click_handler(text))
    button.grid(row=row, column=column, columnspan=columnspan,
                padx=3, pady=3, sticky="nsew")


rows = [["7", "8", "9"],
        ["4", "5", "6"],
        ["1", "2", "3"],
        ["0", ".", "C"]]
for r, row in enumerate(rows, start=1):
    for c, text in enumerate(row):
        make_button(text, r, c)
make_button("=", 5, 0, columnspan=3)


for r, op in enumerate(twonumoperatorsDict, start=1):
    make_button(op, r, 3)
for r, op in enumerate(onenumoperatorsDict, start=1):
    make_button(op, r, 4)

for c in range(5):
    root.columnconfigure(c, weight=1)
for r in range(1, 6):
    root.rowconfigure(r, weight=1)

root.mainloop()