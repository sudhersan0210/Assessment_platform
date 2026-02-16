# Extend Stage 1: After showing result, check if it's positive, negative, or zero and print accordingly.
    # Example:
    # Input: 10, 5, -
    # Output: 
    # Result = 5
    # Positive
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

#Checking results type
if results>0:
    print("Positive")
elif results<0:
    print("Negative")
else:
    print("Zero")