# Name: Shiwank Trivedi | Roll No: 11385 | Unit: 2 | Question: 2.3
import math

class NegativeSqrtError(Exception):
    pass

history = []

def calculate(choice, value, second=None):
    if choice == "1": return value + second
    if choice == "2": return value - second
    if choice == "3": return value * second
    if choice == "4": return value / second
    if choice == "5": return value ** second
    if choice == "6":
        if value < 0: raise NegativeSqrtError("Square root of a negative number is not real")
        return math.sqrt(value)
    if choice == "7":
        if value <= 0: raise ValueError("Logarithm input must be positive")
        return math.log(value)
    if choice == "8": return math.sin(math.radians(value))
    raise ValueError("Invalid operation")

while True:
    print("\n1.Add 2.Subtract 3.Multiply 4.Divide 5.Power 6.Sqrt 7.Log 8.Sin 0.Exit")
    choice = input("Choose operation: ")
    if choice == "0":
        print("Calculator closed.")
        break
    try:
        a = float(input("Enter first value: "))
        b = float(input("Enter second value: ")) if choice in {"1","2","3","4","5"} else None
        result = calculate(choice, a, b)
    except (ValueError, ZeroDivisionError, OverflowError, NegativeSqrtError) as error:
        print("Error:", error)
    else:
        history.append((choice, a, b, result))
        print("Result:", round(result, 6))
    finally:
        print("Audit: operation attempt completed.")

print("\nValid calculation history:")
for record in history:
    print(record)
