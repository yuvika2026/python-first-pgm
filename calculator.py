def main():
    try:
        first_number = float(input("Enter the first number: "))
        second_number = float(input("Enter the second number: "))
    except ValueError:
        print("Please enter valid numbers.")
        return

    print("Choose an operation:")
    print("1. Add")
    print("2. Multiply")
    operation = input("Enter 1 or 2: ")

    if operation == "1":
        result = first_number + second_number
    elif operation == "2":
        result = first_number * second_number
    else:
        print("Please choose 1 or 2.")
        return

    print(f"Result: {result}")


if __name__ == "__main__":
    main()
