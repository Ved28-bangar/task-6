while True:
    print("\nSimple Interest Calculator")

    
    P = float(input("Enter Principal amount: "))
    R = float(input("Enter Rate of Interest: "))
    T = float(input("Enter Time (in years): "))

    
    SI = (P * R * T) / 100


    print("Simple Interest is:", SI)


    choice = input("Do you want to calculate again? (yes/no): ")
    if choice.lower() != "yes":
        print("Thank you for using the calculator!")
        break