
# Project 01: Interactive Calculator & Unit Converter

def calculator():
    print("\n--- BASIC CALCULATOR ---")
    print("1. Addition (+)")
    print("2. Subtraction (-)")
    print("3. Multiplication (*)")
    print("4. Division (/)")

    choice = input("Choose operation: ")

    try:
        a = float(input("Enter first number: "))
        b = float(input("Enter second number: "))

        if choice == "1":
            print("Result:", a + b)
        elif choice == "2":
            print("Result:", a - b)
        elif choice == "3":
            print("Result:", a * b)
        elif choice == "4":
            if b == 0:
                print("Error: Cannot divide by zero!")
            else:
                print("Result:", a / b)
        else:
            print("Invalid choice!")

    except ValueError:
        print("Please enter valid numbers!")


def currency_converter():
    print("\n--- CURRENCY CONVERTER ---")
    print("1. INR to USD")
    print("2. USD to INR")
    print("3. INR to EUR")
    print("4. EUR to INR")

    choice = input("Choose conversion: ")

    try:
        amount = float(input("Enter amount: "))

        # Example exchange rates (update when needed)
        if choice == "1":
            print("USD:", amount / 90)
        elif choice == "2":
            print("INR:", amount * 90)
        elif choice == "3":
            print("EUR:", amount / 105)
        elif choice == "4":
            print("INR:", amount * 105)
        else:
            print("Invalid choice!")

    except ValueError:
        print("Please enter a valid amount!")


def unit_converter():
    print("\n--- UNIT CONVERTER ---")
    print("1. Kilometers to Miles")
    print("2. Miles to Kilometers")
    print("3. Kilograms to Pounds")
    print("4. Pounds to Kilograms")
    print("5. Celsius to Fahrenheit")
    print("6. Fahrenheit to Celsius")

    choice = input("Choose conversion: ")

    try:
        value = float(input("Enter value: "))

        if choice == "1":
            print("Miles:", value * 0.621371)
        elif choice == "2":
            print("Kilometers:", value / 0.621371)
        elif choice == "3":
            print("Pounds:", value * 2.20462)
        elif choice == "4":
            print("Kilograms:", value / 2.20462)
        elif choice == "5":
            print("Fahrenheit:", (value * 9/5) + 32)
        elif choice == "6":
            print("Celsius:", (value - 32) * 5/9)
        else:
            print("Invalid choice!")

    except ValueError:
        print("Please enter a valid number!")


# Main program
while True:
    print("\n================================")
    print(" INTERACTIVE CALCULATOR")
    print("       & UNIT CONVERTER")
    print("================================")
    print("1. Calculator")
    print("2. Currency Converter")
    print("3. Unit Converter")
    print("4. Exit")

    option = input("Enter your choice: ")

    if option == "1":
        calculator()
    elif option == "2":
        currency_converter()
    elif option == "3":
        unit_converter()
    elif option == "4":
        print("Thank you for using the program!")
        break
    else:
        print("Invalid choice! Try again.")
