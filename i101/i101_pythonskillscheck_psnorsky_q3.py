####Word Guessing Game####
####You certify that the below work is entirely your own without using outside
####resources
#### Payton Snorsky ####
#### 11/3/2024 ####
#between the four empty " " put in your favorite Indiana University locations


#Step 1: I select my favrotie places on campus
iconic_locations = ["samplegates", "forestdininghall", "kilroyssports", "hoosierstadium", "luddyhall"]


# Step 2: Randomly select one of my favorite locations
import random
secret_IUlocation = random.choice(iconic_locations)
secret_length = len(secret_IUlocation)
guessed_letters = set()
incorrect_guesses = 0
max_guesses = 10

print(f"Welcome to the IU Location Guessing Game!")
print(f"The secret location has {secret_length} letters.")

# Step 3: Make the display of hyphens and letters
display_word = ['_' for _ in secret_IUlocation]

while incorrect_guesses < max_guesses:
   print("\nCurrent guess: " + ' '.join(display_word))
   print(f"Guessed letters: {', '.join(sorted(guessed_letters))}")
   print(f"You have {max_guesses - incorrect_guesses} guesses left.")
   
   user_guess = input("Guess a letter (or type 'stop' to exit): ").lower()
   
   if user_guess == 'stop':
       print("Thanks for playing!")
       break
   
   # Check for an acceptable input
   if len(user_guess) != 1 or not user_guess.isalpha():
       print("Please enter a single letter.")
       continue
   
   
   guessed_letters.add(user_guess)
   
   # Step 4: Check if the guess is correct or if its wrong
   if user_guess in secret_IUlocation:
       print(f"Good guess! '{user_guess}' is in the word.")
       # Reveal the guessed letter in the display
       for index, letter in enumerate(secret_IUlocation):
           if letter == user_guess:
               display_word[index] = user_guess
   else:
       print(f"Sorry, '{user_guess}' is not in the word.")
       incorrect_guesses += 1
   
   # Step 5: Check if the user has won
   if '_' not in display_word:
       print(f"Congratulations! You've guessed the location: {secret_IUlocation}.")
       break
else:
   print(f"Sorry, the location was: {secret_IUlocation}.")