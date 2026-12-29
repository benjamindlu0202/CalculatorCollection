import math as m
#prompt input for first number
x = int(input("type number "))
#prompt input for operator 
operator =input("type operator ")
#prompt input for second number
y = int(input("type number "))
#give calculation 
if operator == "+":
    print(x + y)
elif operator == "-":
    print(x-y)
elif operator == "*":
    print(x*y)
elif operator == "/" and y == 0:
    print("Undefined")
elif operator == "/":
    print(x/y)
elif operator == "sqrt" and y < 0:
    print("undefined")
elif operator == "sqrt":
    print(x * m.sqrt(y))
elif operator == "sin":
    print(x * m.sin(y))
elif operator == "cos":
    print(x * m.cos(y))
elif operator == "tan":
    print(m.atan2(y,x))
elif operator == "!":
    print(m.factorial(x) * y)



