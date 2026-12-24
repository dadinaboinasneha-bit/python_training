try:
    num1 = int(input("Enter first number: "))
    num2 = int(input("Enter second number: "))
    print("------------------------------")
    print("Choose an operation:")
    print("1. Addition (+)")
    print("2. Subtraction (-)")
    print("3. Multiplication (*)")
    print("4. Division (/)")
    choice = int(input("Enter your choice: "))
    if choice == 1:
        print("Result:", num1 + num2)
    elif choice == 2:
        print("Result:", num1 - num2)
    elif choice == 3:
        print("Result:", num1 * num2)
    elif choice == 4:
        print("Result:", num1 / num2)
    else:
        print("Invalid choice!")
except ValueError:
    print("Error: Please enter valid numbers!")
except ZeroDivisionError:
    print("Error: Division by zero is not allowed!")
finally:
    print("Calculator execution completed!")