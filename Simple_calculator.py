# simple calculator 
def Vets_calc():
    print("Welcome to my calculator ^^\nWe can perform every simple calculation\nDivide, Multiply, Add, Subtract...")

    greet = input("Enter what would you like to do:\n1. Divide\n2. Multiply\n3. Add\n4. Subtract\n5. Exit\n")

    if greet.lower() == "divide":
        print("Sure, Let's do it!")
        a = int(input("Enter the dividend: "))
        b = int(input("Enter the divisor: "))
        print("The Quotient is", a / b)

    elif greet.lower() == "multiply":
        print("Sure, Let's do it!")
        numbers = []
        product = 1
        while True:
            text = input("Enter the number (type stop to exit): ")
            if text.lower() == "stop":
                break
            print("You opted for", text)
            try:
                text = int(text) 
                numbers.append(text)
                product *= text
            except:
                print("Invalid input, Enter valid number: ")
        if numbers:
            print("The multiplication is", product)
        else:
            print("You haven't entered anything")

    elif greet.lower() == "add":
        print("Sure, Let's do it!")
        numbers = []
        addition = 0
        while True:
            text = input("Enter the number (type add to calculate): ")
            if text.lower() == "add":
                break
            print("You opted for", text)
            try:
                text = int(text) 
                numbers.append(text)
                addition += text
            except:
                print("Invalid input, Enter valid number: ")
        if numbers:
            print("The addition is", addition)
        else:
            print("You haven't entered anything")

    else:  # subtraction
        print("Sure, Let's do it!")
        a = int(input("Enter the First Number: "))
        b = int(input("Enter the Second Number: "))
        print("Result", a - b)


Vets_calc()