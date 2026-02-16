# Stage 1: Basic Calculator
# Create a calculator that takes two numbers and an operator (+, -, *, /) and shows the result.

# Constraints:

# Handle division by zero
# Use if-elif-else statements
# Example:

# Input: 10, 5, +
# Output: Result = 15
num1=float(input("Enter the number1:"))
num2=float(input("Enter the number2:"))
op=input("Choose the operator,+,-,*,/:")
if op=="+":#plus
    results=num1+num2
    print("Result of your addition is:",results)
elif op=="-":#sub
    results=num1-num2
    print("Result of your subration is:",results)
elif op=="*":#multiple
    results=num1*num2
    print("Result of your multiply is:",results)
elif op=="/":#div
    if num2==0:#incase the num2 is zero
        print("Error!! Division by Zero is not allowed, Please try some other positive number")
    else:
        results=num1/num2
        print("Result of your division is:",results)

else:
    print("invalid operator, Try the best on the displays")
