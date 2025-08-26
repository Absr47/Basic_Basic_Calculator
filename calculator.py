# A simple calculator program in Python that performs addition, subtraction, multiplication, and division.

def calculator():
    """
    This function prompts the user for two numbers and an operator,
    then performs the corresponding calculation and prints the result.
    """
    try:
        # Get the first number from the user.
        num1 = float(input("Enter the first number: "))
        
        # Get the second number from the user.
        num2 = float(input("Enter the second number: "))
        
        # Get the operator from the user.
        operator = input("Enter an operator (+, -, *, /): ")

        # Variable to store the result of the calculation.
        result = 0.0

        # Perform the calculation based on the operator.
        if operator == '+':
            result = num1 + num2
            print(f"{num1} + {num2} = {result}")
        elif operator == '-':
            result = num1 - num2
            print(f"{num1} - {num2} = {result}")
        elif operator == '*':
            result = num1 * num2
            print(f"{num1} * {num2} = {result}")
        elif operator == '/':
            # Check for division by zero.
            if num2 == 0:
                print("Error: Division by zero is not allowed.")
            else:
                result = num1 / num2
                print(f"{num1} / {num2} = {result}")
        else:
            # Handle invalid operator input.
            print("Invalid operator. Please use +, -, *, or /.")
            
    except ValueError:
        # Handle cases where the user inputs non-numeric values for numbers.
        print("Invalid input. Please enter numbers for the calculations.")
    
# Run the calculator function.
if __name__ == "__main__":
    calculator()

