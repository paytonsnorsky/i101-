# user_input = input("Please type a compliment: ")
# user_input = user_input.split()
# print (user_input)
# user_input[3] = "beautiful"
# print(user_input)

#calc 8
# import random
# user_input = input("Please type a compliment: ")
# user_input = user_input.split()
# user_length = len(user_input)
# for word in user_input:
#     if word == "adj":
#         adjective = random.choce(["cool", "spiffy", "neat"])
#         user_input [current_index] = adjective
#         current_index+=1
#         #print(user_input)
# user_input = " ".join(user_input)
# print(user_input)   

# st = ''
# for word in user_input:
#     st += word + ''
#     print (st)

import random
user_input = input("Please type a compliment: ")
user_input = user_input.split()
user_length = len(user_input)
for user_ind in range (user_length):
   if user_input[user_ind] == "adj":
       adjective = random.choice(["cool", "spiffy", "neat"])
       user_input[user_ind] = adjective

st = ""
for word in user_input:
   st += word + " "
print(st)