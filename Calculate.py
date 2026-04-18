
def instructions():
    print("You can perform the following operations:")
    print("+ : Add")
    print("- : Subtract")
    print("* : Multiply")
    print("/ : Divide")
    print("= : Equal to")
    print("C : Clear")
    print("EXIT : Exit the program")


def calculation(a, b, operator):
    if operator == '+':
        return a + b
    elif operator == '-':
        return a - b
    elif operator == '*':
        return a * b
    elif operator == '/':
        if b == 0:
            print("Error: Division by zero")
            return a
        return a / b
    else:
        return "Invalid operator"
    

def getOperator():
    op = input("Enter the operator: ")
    op = op.strip()  # Remove any whitespace
    op = op.upper()

    if op in ['+', '-', '*', '/', '=', 'C', 'EXIT']:
        return op

    else:
        print("Invalid operator. Please try again.")
        return getOperator()  # Recursively call to get a valid operator


def validNum(getnumber):
    try:
        return float(input(getnumber))
    except ValueError:
        print("Invalid number. Please enter a valid number.")
        return validNum(getnumber)


'''
______________________________________________________________________
                functions

'''

def getNum2(num1):

    operator = getOperator()          
    
    if operator == 'C':
        result = 0
        print("Cleared. Current sum is:", result)
        getNum1(result)  # Restart the operation after clearing
        return
    
    elif operator == '=':
        print("Current sum is:", num1)   
        getNum2(num1)  # Ask for the next operator
        return
    
    elif operator == 'EXIT':
        print("Exiting the program.")
        exit()
    
    b = validNum("Enter the second number: ")
    result = calculation(num1, b, operator)
    
    print(f"{num1} {operator} {b} = {result}")
    getNum2(result)  


def getNum1(result):
    a = validNum("Enter the first number: ")
    result = a
    getNum2(result)

##--------------------------------------------------------------------

if __name__ == "__main__":

    result = 0
    instructions()
    getNum1(result)





