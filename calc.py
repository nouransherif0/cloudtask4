# simple calculator functions

def add(a, b):
    return a + b

def sub(a, b):
    return a - b

def mul(a, b):
    return a * b

def div(a, b):
    # avoid dividing by zero
    if b == 0:
        raise ValueError("cannot divide by zero")
    return a / b
