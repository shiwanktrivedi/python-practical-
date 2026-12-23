# Name: Shiwank Trivedi | Roll No: 11385 | Unit: 2 | Question: 2.2
operations = 0

def factorial(n):
    if n < 0: raise ValueError("Factorial is not defined for negative numbers")
    return 1 if n <= 1 else n * factorial(n - 1)

def fibonacci(n):
    if n < 0: raise ValueError("Enter a non-negative term count")
    if n <= 1: return n
    return fibonacci(n - 1) + fibonacci(n - 2)

def list_sum(values):
    return 0 if not values else values[0] + list_sum(values[1:])

def describe(value, message="Result"):
    global operations
    operations += 1
    print(f"{message}: {value}")

def search_item(items, target, index=0):
    if index == len(items): return -1
    if items[index] == target: return index
    return search_item(items, target, index + 1)

print("FACTORIAL (5):", factorial(5))
terms = 7
print("FIBONACCI:", [fibonacci(i) for i in range(terms)])
numbers = [4, -2, 8, 3, -1, 6]
print("RECURSIVE SUM:", list_sum(numbers))
print("SEARCH 8 INDEX:", search_item(numbers, 8))
describe("Python", message="Default/keyword argument demo")

cleaned = list(filter(lambda x: x >= 0, numbers))
evens = list(filter(lambda x: x % 2 == 0, cleaned))
transformed = list(map(lambda x: round(x * 0.90, 2), evens))
print("Original list:", numbers)
print("Non-negative values:", cleaned)
print("Even values:", evens)
print("After 10% discount:", transformed)
print("Operations executed:", operations)
