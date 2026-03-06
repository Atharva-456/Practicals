import math

# ---------- Function Definitions ----------
def add():
    a = float(input("Enter first number: "))
    b = float(input("Enter second number: "))
    print("Result =", a + b)

def subtract():
    a = float(input("Enter first number: "))
    b = float(input("Enter second number: "))
    print("Result =", a - b)

def multiply():
    a = float(input("Enter first number: "))
    b = float(input("Enter second number: "))
    print("Result =", a * b)

def divide():
    a = float(input("Enter first number: "))
    b = float(input("Enter second number: "))
    if b != 0:
        print("Result =", a / b)
    else:
        print("Cannot divide by zero")

def square():
    a = float(input("Enter number: "))
    print("Square =", a ** 2)

def cube():
    a = float(input("Enter number: "))
    print("Cube =", a ** 3)

def square_root():
    a = float(input("Enter number: "))
    if a >= 0:
        print("Square Root =", math.sqrt(a))
    else:
        print("Invalid input")

# ---------- Main Program ----------
while True:
    print("\n===== MULTI OPERATION CALCULATOR =====")
    print("""
1. Add
2. Subtract
3. Multiply
4. Divide
5. Square
6. Cube
7. Square Root
8. Exit
""")
    choice = int(input("Enter your choice (1-8): "))
    
    match choice:
        case 1: add()
        case 2: subtract()
        case 3: multiply()
        case 4: divide()
        case 5: square()
        case 6: cube()
        case 7: square_root()
        case 8:
            print("Thank you for using the calculator 😊")
            break
        case _:
            print("Invalid choice. Please try again.")
