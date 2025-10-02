import art
print(art.logo)
def add(n1, n2):
    return n1 + n2

def subtract(n1, n2):
    return n1 - n2

def multiply(n1, n2):
    return n1 * n2

def divide(n1, n2):
    return n1 / n2

dictionary = {
    "+": add,
    "-": subtract,
    "*": multiply,
    "/": divide
}

def calculator():
    n1 = float(input("What's the first number: "))
    to_continue = True
    while to_continue:
        opr = input("What's the operation: \n ")
        n2 = float(input("What's the second number: "))

        for key in dictionary:
            if opr == key:
                operator = dictionary[key]
                result = operator(n1, n2)
                print(f"{n1} {key} {n2} = {result}")
        to_continue_answer = input("Would you like to continue? (y/n): ")
        if to_continue_answer == "y":
            n1 = result
            calculator()
        else:
            to_continue = False
            print("\n" * 20)
            print("Thanks for using Fanin's Calculator :)")

calculator()