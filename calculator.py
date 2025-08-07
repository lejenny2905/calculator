
#### 🐍 `calculator.py` (The actual code)
```python
def add(a, b):
    return a + b

def subtract(a, b):
    return a - b

def multiply(a, b):
    return a * b

def divide(a, b):
    if b == 0:
        return "Cannot divide by zero"
    return a / b

# Example usage:
if __name__ == "__main__":
    print("5 + 2 =", add(5, 2))
    print("5 - 2 =", subtract(5, 2))
    print("5 * 2 =", multiply(5, 2))
    print("5 / 2 =", divide(5, 2))
