while True:
    print("===============================")
    print("welcome to my program")
    print("===============================")

    print("1. About Me Card")
    print("2. Unit Converter")
    print("3. Currency Converter")
    print("4. Exit")

    choice=int(input("enter your choice:"))

    if choice==1:
        name=input("enter your name:")
        age=int(input("enter your age:"))
        college=input("enter your college name:")
        branch=input("enter your branch:")
        hobbies=input("enter your hobbies:")
        goal=input("enter your goal:")

        print("\n====================================")
        print("About Me Card")
        print("====================================")
        print(f"Name: {name}")
        print(f"Age: {age}")
        print(f"College: {college}")
        print(f"Branch: {branch}")
        print(f"Hobbies: {hobbies}")
        print(f"Goal: {goal}")
        print("====================================")
    elif choice==2:
         print("\nUNIT CONVERTER")
         print("1. Kilometers to Meters")
         print("2. Meters to Kilometers")
         print("3. Celsius to Fahrenheit")

         unit = int(input("Enter your choice: "))

         if unit == 1:
            km = float(input("Enter kilometers: "))
            meters = km * 1000
            print("Meters:", meters)

         elif unit == 2:
            meters = float(input("Enter meters: "))
            km = meters / 1000
            print("Kilometers:", km)

         elif unit == 3:
            celsius = float(input("Enter Celsius: "))
            fahrenheit = (celsius * 9/5) + 32
            print("Fahrenheit:", fahrenheit)

         else:
            print("Invalid unit choice!")
    elif choice == 3:

        print("\nCURRENCY CONVERTER")
        print("1. INR to USD")
        print("2. USD to INR")

        currency = int(input("Enter your choice: "))

        # Example exchange rate: 1 USD = 87 INR
        if currency == 1:
            inr = float(input("Enter amount in INR: "))
            usd = inr / 87
            print("Amount in USD:", round(usd, 2))

        elif currency == 2:
            usd = float(input("Enter amount in USD: "))
            inr = usd * 87
            print("Amount in INR:", round(inr, 2))

        else:
            print("Invalid currency choice!")

    # Exit
    elif choice == 4:
        print("Thank you for using our application!")
        break
    else:
        print("Invalid choice! Please try again.")
