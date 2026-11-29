
class InvalidOperationError(Exception):
    pass
def calculator(num1, num2, operator):

    if operator == "+":
        return num1 + num2

    elif operator == "-":
        return num1 - num2

    elif operator == "*":
        return num1 * num2

    elif operator == "/":
        if num2 == 0:
            raise ZeroDivisionError("Cannot divide by zero!")

        return num1 / num2

    else:
        raise InvalidOperationError("Unsupported operator!")


# Step 3: Main program with loop
while True:

    print("\n===== SAFE CALCULATOR =====")

    try:
        # Get two numeric values
        num1 = float(input("Enter first number: "))
        num2 = float(input("Enter second number: "))

        # Get operation
        operator = input("Enter operation (+, -, *, /): ").strip()

        # Perform calculation
        result = calculator(num1, num2, operator)

        print("Result:", result)

    except ValueError:
        print("Error: Please enter valid numeric values!")

    except ZeroDivisionError as error:
        print("Error:", error)

    except InvalidOperationError as error:
        print("Error:", error)

    finally:
        print("Calculation attempt completed!")

    # Ask user to retry
    choice = input("\nDo you want to calculate again? (yes/no): ").strip().lower()

    if choice != "yes":
        print("Thank you for using Safe Calculator!")
        break
