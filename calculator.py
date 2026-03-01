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


OPERATIONS = {
    "+": add,
    "-": subtract,
    "*": multiply,
    "/": divide,
}


def main():
    print("Basic Calculator")
    print("Operations: +, -, *, /")
    print("Type 'quit' to exit.\n")

    while True:
        user_input = input("Enter expression (e.g. 2 + 3): ").strip()
        if user_input.lower() == "quit":
            print("Goodbye!")
            break

        parts = user_input.split()
        if len(parts) != 3:
            print("Invalid format. Use: <number> <operator> <number>")
            continue

        try:
            a = float(parts[0])
            op = parts[1]
            b = float(parts[2])
        except ValueError:
            print("Invalid numbers. Please try again.")
            continue

        if op not in OPERATIONS:
            print(f"Unknown operator '{op}'. Use +, -, *, /")
            continue

        try:
            result = OPERATIONS[op](a, b)
            print(f"= {result}\n")
        except ValueError as e:
            print(f"Error: {e}\n")


if __name__ == "__main__":
    main()
