calculator_history = ["Started program"]
operations = ["Add", "Subtract", "Multiply", "Divide", "Power", "Square Root", "View History", "Exit"]

def space_out(spaces):
    i = 0
    while i < spaces:
        print()
        i += 1

def get_data():
    while True:
        first_num = input("First number: ")
        try:
            float(first_num)
            second_num = input("Second number: ")
            try:
                float(second_num)
                first_num = float(first_num)
                second_num = float(second_num)
                return first_num, second_num
            except ValueError:
                print("Invalid format")
        except ValueError:
            print("Invalid format")

def print_operations():
    i = 0
    while i < len(operations):
        print(operations[i] + " (" + str(i + 1) + ")")
        i += 1
    space_out(1)

def calculate():
    while True:
        print_operations()
        operation = input("Desired operation (type number): ")
        if operation == "1":  # ADDITION
            first_num, second_num = get_data()
            output = first_num + second_num
            print("The sum of " + str(first_num) + " and " + str(second_num) + " is " + str(output))
            calculator_history.append(str(first_num) + "+" + str(second_num) + "=" + str(output))
        elif operation == "2":  # SUBTRACTION
            first_num, second_num = get_data()
            output = first_num - second_num
            print("The difference of " + str(first_num) + " and " + str(second_num) + " is " + str(output))
            calculator_history.append(str(first_num) + "-" + str(second_num) + "=" + str(output))
        elif operation == "3":  # MULTIPLICATION
            first_num, second_num = get_data()
            output = first_num * second_num
            print("The product of " + str(first_num) + " and " + str(second_num) + " is " + str(output))
            calculator_history.append(str(first_num) + "*" + str(second_num) + "=" + str(output))
        elif operation == "4":  # DIVISION
            first_num, second_num = get_data()
            if second_num == 0:
                print("funny guy we got over here")
                calculator_history.append("user tried being a loser and breaking my program")
            else:
                output = first_num / second_num
                print("The quotient of " + str(first_num) + " and " + str(second_num) + " is " + str(output))
                calculator_history.append(str(first_num) + "/" + str(second_num) + "=" + str(output))
        elif operation == "5":  # POWER
            first_num, second_num = get_data()
            output = first_num ** second_num
            print(str(first_num) + " to the power of " + str(second_num) + " is " + str(output))
            calculator_history.append(str(first_num) + "**" + str(second_num) + "=" + str(output))
        elif operation == "6":  # SQRT
            first_num, second_num = get_data()
            exponent = 1 / second_num
            output = first_num ** exponent
            print("The " + str(second_num) + " root of " + str(first_num) + " is " + str(output))
            calculator_history.append(str(first_num) + " to this root > " + str(second_num) + "=" + str(output))
        elif operation == "7":  # HISTORY
            print(calculator_history)
        elif operation == "8":  # QUIT
            break
        else:
            print("Invalid command")

print("<===> PYTHON TERMINAL CALCULATOR <===>")
space_out(1)
calculate()