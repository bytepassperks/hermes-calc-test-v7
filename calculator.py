"
# Calculator App
# Simple Python functions for basic arithmetic operations

def add(a, b):
    return a + b

def subtract(a, b):
    return a - b

def multiply(a, b):
    return a * b

def divide(a, b):
    if b == 0:
        raise ValueError("Cannot divide by zero")
    return a / b

# Example usage\nif __name__ == "__main__":\n    print(add(1, 2))           # 3\n    print(subtract(3,  -2))    # 5\n    print(multiply(7,  6))     # 42\n    print(divide(8,  4))       # 2\n"
