# define a function to show history
def show():
    with open("calculator_history.txt", "r") as f:
        lines= f.readlines()
        if not lines :
            print( f"file is empty")
        else:
            for line in reversed(lines):
                print(line.strip())


# define a function to save history
def save(result):
    with open("calculator_history.txt", "a") as f:
        f.write(f"{user_input.strip()} = {result}\n")

# define a function to clear history
def clear():
    with open("calculator_history.txt", "w") as f:
        f.write("")

# we do not need this function since using eval()
def equation():
    parts = user_input.strip().split()
    parts[0] = int(parts[0])
    parts[2] = int(parts[2])
    if parts[1] == "+":
        result = parts[0] + parts[2] 
    elif parts[1] == "-":
        result = parts[0] - parts[2]
    elif parts[1] == "*":
        result = parts[0] * parts[2]
    elif parts[1] == "/":
        if parts[2] == 0:
            print("Invalid division!")
        else:
            result = parts[0] / parts[2]
    return result 

# intro line
print("You can do the following:  \n If you want to clear history-> type clear\n To see history -> type show\n Pass an equation(eg. 2+3) for calculation\n You can exit the program anytime")

# start the loop
while True:
    try:    
        user_input = input("Enter your input : ")
        if user_input.strip().lower() == "clear":
            clear()
        elif user_input.strip().lower() == "show":
            show()
        elif user_input.strip().lower() == "exit":
            break
        else:
        # restrict eval() operations    
            try:
                result = eval(user_input, {"__builtins__":None}, {}) # The first dictionary defines the Global Scope, deletes all built-ins for eval(). The second dictionary defines the Local Scope, keeps your variables private.
                print(result)
                save(result)
            except Exception:
                print("Only +,-,*,/,%,** operations are allowed.")
    except Exception as e:
        print("Invalid Input.......")
print(f"Thank You!")