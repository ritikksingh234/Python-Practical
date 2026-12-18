# Name: Ritik Kumar Singh
# Roll Number: RU-25-11184
# Unit: 2
# Question Number: 2.2

operations = 0

def fibonacci(n):
    if n <= 1:
        return n
    return fibonacci(n - 1) + fibonacci(n - 2)

def factorial(n):
    if n <= 1:
        return 1
    return n * factorial(n - 1)

def recursive_sum(values):
    if not values:
        return 0
    return values[0] + recursive_sum(values[1:])

def recursive_binary_search(values, target, low=0, high=None):
    if high is None:
        high = len(values) - 1
    if low > high:
        return -1
    mid = (low + high) // 2
    if values[mid] == target:
        return mid
    if target < values[mid]:
        return recursive_binary_search(values, target, low, mid - 1)
    return recursive_binary_search(values, target, mid + 1, high)

def add(a, b=0):
    global operations
    operations += 1
    return a + b

def show_message(message, prefix="Result"):
    print(prefix + ":", message)

def pipeline(numbers):
    clean = list(filter(lambda x: x >= 0, numbers))
    evens = list(filter(lambda x: x % 2 == 0, clean))
    squared = list(map(lambda x: x ** 2, evens))
    discounted = list(map(lambda x: round(x * 0.90, 2), squared))
    return clean, evens, squared, discounted

while True:
    print("\n1. Fibonacci  2. Factorial  3. Recursive list sum")
    print("4. Recursive binary search  5. Function arguments/scope")
    print("6. Lambda/filter/map pipeline  0. Exit")
    choice = input("Choose: ").strip()

    if choice == "0":
        break
    elif choice == "1":
        n = int(input("Number of terms (0-20): "))
        if 0 <= n <= 20:
            print([fibonacci(i) for i in range(n)])
        else:
            print("Enter a value from 0 to 20.")
    elif choice == "2":
        n = int(input("Enter a non-negative integer (0-900): "))
        if 0 <= n <= 900:
            print("Factorial:", factorial(n))
        else:
            print("Invalid number.")
    elif choice == "3":
        values = list(map(int, input("Enter numbers separated by spaces: ").split()))
        print("Recursive sum:", recursive_sum(values))
    elif choice == "4":
        values = sorted(map(int, input("Enter sorted numbers: ").split()))
        target = int(input("Target: "))
        print("Index:", recursive_binary_search(values, target))
    elif choice == "5":
        a = int(input("First number: "))
        b = int(input("Second number (default 0): ") or 0)
        show_message(add(a, b), prefix="Addition")
        print("Global operation count:", operations)
    elif choice == "6":
        values = list(map(int, input("Enter numbers: ").split()))
        clean, evens, squared, discounted = pipeline(values)
        print("Non-negative values:", clean)
        print("Even values:", evens)
        print("Squared values:", squared)
        print("Squared values after 10% discount:", discounted)
    else:
        print("Invalid choice. Try again.")
