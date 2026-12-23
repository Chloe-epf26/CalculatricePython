def addition(a, b):
    return a + b

def soustraction(a, b):
    return a - b

def multiplication(a, b):
    return a * b

def division(a, b):
    if b == 0:
        return "impossible (division par zero)"
    return a / b

a = float(input("Premier nombre : "))
b = float(input("Second nombre : "))
print("Addition :", addition(a, b))
print("Soustraction :", soustraction(a, b))
print("Multiplication :", multiplication(a, b))
print("Division :", division(a, b))