import math as m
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
    return tan(x)
def factorial(x):
    if x < 0:
        return "undefined"
    else:
        return m.factorial(x)
def exponentiate(x,y):
    return x ** y 
alloperators = ["*", "+", "/", "-", "^", "tan", "sin", "cos", "!", "sqrt"]
twonumoperatorsDict = {"*": mult, "+": add, "/": divide, "-": subtract, "^": exponentiate}
onenumoperatorsDict = {"sin": sin, "cos": cos, "!": factorial, "sqrt": sqrt, "tan": tan}
def calculator():
    #ask for operator
    operator = input("What is your operator? ")
    #check operator is valid 
    if operator not in alloperators:
        print("Undefined")
    #if operator is only requires one number ask for number
    elif operator in onenumoperatorsDict:
        #prompt input for first number
        x = int(input("operand? "))
        func = onenumoperatorsDict[operator]
        print(func(x))
    elif operator in twonumoperatorsDict:
        #prompt input for first number
        x = int(input("type number "))
        #prompt input for second number
        y = int(input("type number "))
        #give calculation 
        func = twonumoperatorsDict[operator]
        print(func(x,y))

calculator()


