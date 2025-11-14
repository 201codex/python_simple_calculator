import random
import art
print(art.logo)

def add(n1, n2):
    return n1 + n2
def subtract(n1, n2):
    return n1 - n2
def multiply(n1, n2):
    return n1 * n2
def divide(n1, n2):
    return n1 / n2

symbols = {
    "+": add,
    "-": subtract,
    "*": multiply,
    "/": divide,
}

def calculator():
    accumulation = True
    num1 = float(input("Type the first number: "))

    while accumulation:
        print("+\n-\n*\n/\n")
        operation_symbol = input("Pick an operation: ")
        num2 = float(input("Type another number: "))
        answer = symbols[operation_symbol](num1, num2)
        print(f"{num1} {operation_symbol} {num2} = {answer}")
        choice = input(f"Type 'y' to continue calculating with {answer} or type 'n' to start new calculation\n")

        if choice == "y":
            num1 = answer
        else:
            accumulation = False
            print("\n" * 100)

calculator()