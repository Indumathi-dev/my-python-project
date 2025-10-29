#Simple calculator module
print("Welcome to the Simple Calculator!")
number1 =input("Enter first number: ")
number2 =input("Enter second number: ")
sum = float(number1) + float(number2)
print("The sum of {0} and {1} is {2}".format(number1, number2, sum))
difference = float(number1) - float(number2)
print("The difference of {0} and {1} is {2}".format(number1, number2, difference))
product = float(number1) * float(number2)           
print("The product of {0} and {1} is {2}".format(number1, number2, product))
if float(number2) != 0:
    quotient = float(number1) / float(number2)
    print("The quotient of {0} and {1} is {2}".format(number1, number2, quotient))
else:
    print("Cannot divide by zero")  
    
modulus = float(number1) % float(number2)
print("The modulus of {0} and {1} is {2}".format(number1, number2, modulus))
exponentiation = float(number1) ** float(number2)
print("The exponentiation of {0} to the power of {1} is {2}".format(number1, number2, exponentiation))  
floor_division = float(number1) // float(number2)
print("The floor division of {0} and {1} is {2}".format(number1, number2, floor_division))
print("Calculator operations completed.")


