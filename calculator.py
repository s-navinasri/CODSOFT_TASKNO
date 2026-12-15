"""
Simple Calculator (CodSoft Internship - Task 2)
Asks for two numbers and an operation, then shows the result.
Operations: + (add), - (subtract), * (multiply), / (divide)
"""


def get_number(prompt):
    """Keep asking until the user types a valid number."""
    while True:
        try:
            return float(input(prompt))
        except ValueError:
            print("Invalid input. Please enter a number.")


def get_operation():
    """Keep asking until the user picks a valid operation."""
    while True:
        print("\nChoose an operation:")
        print("  1. Addition (+)")
        print("  2. Subtraction (-)")
        print("  3. Multiplication (*)")
        print("  4. Division (/)")
        choice = input("Enter your choice (1-4 or + - * /): ").strip()
        symbols = {"1": "+", "2": "-", "3": "*", "4": "/"}
        if choice in symbols:
            return symbols[choice]
        if choice in symbols.values():
            return choice
        print("Invalid choice. Please try again.")


def calculate(a, b, op):
    """Perform the calculation. Returns None if division by zero."""
    if op == "+":
        return a + b
    if op == "-":
        return a - b
    if op == "*":
        return a * b
    if op == "/":
        if b == 0:
            return None
        return a / b


def format_number(n):
    """Show 5.0 as 5, but keep 2.5 as 2.5."""
    return int(n) if n == int(n) else round(n, 6)


def main():
    print("=" * 30)
    print("      SIMPLE CALCULATOR")
    print("=" * 30)

    while True:
        num1 = get_number("\nEnter first number: ")
        num2 = get_number("Enter second number: ")
        op = get_operation()

        result = calculate(num1, num2, op)

        if result is None:
            print("\nError: Cannot divide by zero.")
        else:
            print(f"\nResult: {format_number(num1)} {op} "
                  f"{format_number(num2)} = {format_number(result)}")

        again = input("\nDo you want to calculate again? (y/n): ").strip().lower()
        if again != "y":
            print("Thank you for using the calculator. Goodbye!")
            break


if __name__ == "__main__":
    main()
