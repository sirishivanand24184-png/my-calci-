"""
Calculator Module - Basic arithmetic operations
Students will extend this with more functions
"""

def add(a, b):
    """Add two numbers together"""
    return a + b

def subtract(a, b):
    """Subtract b from a"""
    return a - b

# TODO: Students will add multiply, divide, power, sqrt functions
def multiply(a, b): 
    """Multiply two numbers""" 
    return a * b 
def divide(a, b): 
    """Divide a by b""" 
    return a / b 

if __name__ == "_main_":
    print("🧮 Calculator Module")
    print(f"2 + 3 = {add(2, 3)}")
    print(f"5 - 2 = {subtract(5, 2)}")