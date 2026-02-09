my_number=1


print(my_number+100)

print(my_number-(-100))

print(my_number*101)

print(my_number/(1/101))

#we need to use 101.0 for prescision

credits_to_graduate = 120

current_credits = "30"

years_til_graduation = credits_to_graduate / int(current_credits)

print("I have " + str(years_til_graduation) + " years until I graduate")

info_courses = ["INFO-I 210", "INFO-I 211", "INFO-I 308", "INFO-I 422"]


course_digits = []


for course in info_courses:
   
   catalog_number = course.split()[-1]  
   if catalog_number not in course_digits:
       course_digits.append(catalog_number)


print(course_digits)