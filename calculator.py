while True:
    a = float(input("Enter first number: "))
    b = float(input("Enter second number: "))

    print("select operation:")
    print("1. Add(+)")
    print("2. Subtract(-)")
    print("3. Multiply(*)")
    print("4. Divided(/)")
    print("0. Exit")

    choice = input("Enter choice: ")

    if choice == "1":
        print("Result =", a + b)
        
    elif choice == "2":
        print("Result =", a - b)

    elif choice == "3":
        print("Result =", a * b)

    elif choice == "4":
        if b != 0:
            print("Result =", a / b)

        else:
            print("Error divided by zero not allowed")

    elif choice == "0":
        print("Bye")

    else:
        print("Invalid choice")
