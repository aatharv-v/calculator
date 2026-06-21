import sys

try:
    a = float(input("Enter a number: "))
    b = input("Enter operator (+, -, *, /, **): ").strip()
    c = float(input("Enter another number: "))
except ValueError:
    print("Invalid number entered. Please input numeric values.")
    sys.exit(1)

if b.lower() == "x":
    b = "*"

if b == "+":
    print(a + c)
elif b == "-":
    print(a - c)
elif b == "*":
    print(a * c)
elif b == "/":
    if c == 0:
        print("Error: Division by zero is not allowed.")
    else:
        print(a / c)
elif b == "**":
    print(a ** c)
else:
    print("Invalid operator")
