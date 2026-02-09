####You certify that the below work is entirely your own without using outside
####resources
#### Payton Snorsky ####
#### 11/3/2024 ####
print("Welcome to the Simple Calculator!")

# Input numbers, I used the float function to make the values numbers for the math
num1 = float(input("Enter the first number: "))  
num2 = float(input("Enter the second number: ")) 

print("Select an operation:")
print("1) Addition (+)")
print("2) Subtraction (-)")
print("3) Multiplication (*)")
print("4) Division (/)")

operation = input("Enter the operation (1, 2, 3, or 4): ")

# Check the selected operation (I used the strings for numbers and results to avoid TypeError)
if operation == "1":  # Use '==' for comparison
   result = num1 + num2
   print("The result of " + str(num1) + " + " + str(num2) + " is: " + str(result))
elif operation == "2":  # Use '==' for comparison
   result = num1 - num2
   print("The result of " + str(num1) + " - " + str(num2) + " is: " + str(result))
elif operation == "3":  # Use '==' for comparison
   result = num1 * num2
   print("The result of " + str(num1) + " * " + str(num2) + " is: " + str(result))
elif operation == "4":  # Use '==' for comparison
   if num2 != 0:  # Check for division by zero 
       result = num1 / num2
       print("The result of " + str(num1) + " / " + str(num2) + " is: " + str(result))
   else:
       print("Error: Cannot divide by zero.")
else:
   print("Invalid operation selected.")