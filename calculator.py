def add(a, b):
    return a + b

def subtract(a, b):
    return a - b

def multiply(a, b):
    return a * b

def divide(a, b):
    if b != 0:
        return a / b
    else:
        return "Cannot divide by zero"

if __name__ == "__main__":
    print("Simple Calculator")
    print(f"Addition: {add(5, 3)}")
    print(f"Subtraction: {subtract(5, 3)}")
    print(f"Multiplication: {multiply(5, 3)}")
    print(f"Division: {divide(5, 3)}")