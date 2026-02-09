# TASK ONE
import math

# Ask the user for a number
number = int(input("Enter a number to calculate its factorial: "))

# Initialize factorial result variable
factorial = 1

# Compute the factorial using a loop
for i in range(1, number + 1):
   factorial *= i

# Display the calculated factorial
print(f"The factorial of {number} is: {factorial}")


# TASK TWO

import math

while True:
   # Ask the user for input
   user_input = input("Enter a number (or type 'stop' to exit): ")

   # Check if the user wants to stop
   if user_input.lower() == "stop":
       print("Program has stopped.")
       break

   # Check if the input is a number
   if not user_input.isdigit():
       print(f"{user_input} is not a number. Try again.")
       continue

   # Convert the input to an integer
   number = int(user_input)

   # Initialize factorial result variable
   factorial = 1

   # Compute the factorial using a loop
   for i in range(1, number + 1):
       factorial *= i

   # Display the calculated factorial
   print(f"The factorial of {number} is: {factorial}")



#Task 3

# List of Luddy courses
luddy_courses = [
   "INFO-I 101", "INFO-I 210", "INFO-I 308", "INFO-I 360", "INFO-I 453",
   "CSCI-C 211", "CSCI-C 365", "CSCI-C 311", "CSCI-C 343", "CSCI-B 405",
   "STAT-S 350", "ENGR-E 313", "LLLC-Y 101"
]

# Empty lists to categorize courses
info_courses = []
cs_courses = []
other_courses = []

# Loop through each course and categorize it
for course in luddy_courses:
   if course.startswith("INFO"):
       info_courses.append(course)
   elif course.startswith("CSCI"):
       cs_courses.append(course)
   else:
       other_courses.append(course)

# Print results with dynamic counts
print(f"{info_courses} contains {len(info_courses)} informatics courses")
print(f"{cs_courses} contains {len(cs_courses)} CS courses")
print(f"{other_courses} contains {len(other_courses)} other courses")
