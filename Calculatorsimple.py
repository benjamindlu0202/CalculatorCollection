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


