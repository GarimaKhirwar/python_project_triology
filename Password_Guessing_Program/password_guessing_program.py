# import module random
import random
        
passwords = {
    "easy": ["apple", "dragon", "secret", "monkey"],
    "medium": ["apple2024", "dragon123", "secret!", "monkey1"],
    "hard": ["4ppl3", "dr4g0n", "s3cr3t!", "m0nk3y7"]
}
attempts = {
    "easy": 10,
    "medium": 5,
    "hard": 3
}

# define a save_guesses() function to store guesses
def save_guesses():
        with open("previous_guesses.txt", "a") as f:
            f.write(f'{user} \n') 

# define a show_guesses() function 
def show_guesses():
     try:
          with open("previous_guesses.txt","r") as f:
               lines = f.readlines()
               for line in lines:
                    print(line.strip())
               if not lines:
                   print("No guesses yet!")     
     except FileNotFoundError:
          print(f"Please play the game first!")

# define a clear() function to clear contents of the file
def clear():
    with open("previous_guesses.txt", "w") as f:
        f.write("")

# main logic
# define password_game() function 
def password_game(no_of_guesses, target_to_guess):          
    attempt = 0
    while True:
        global user 
        # input from the user
        user = input("Enter your guess or type 'show' for previous guesses: ").strip().lower()
        if user.strip().lower() == "show": 
            show_guesses()
            continue
        else:
            save_guesses() # save input 
        attempt += 1
        if user == target_to_guess:
            print(f"You guessed the password correctly in {attempt} attempts") 
            break
        # provide hint to the user
        hint = ""
        for i in range(len(user)):
            if i<len(user) and user[i]==target_to_guess[i]: # correct letters and at what position
                hint += target_to_guess[i]
            else:
                hint += '_'
        print(f"Hint:{hint}")
        if attempt==no_of_guesses:
            print(f"You have exhausted your {attempt} attempts")        
            break

print("----Welcome to password guessing!----\n For previous guesses type 'show'")

# start the loop
while True:
    clear()    
    level = input("Choose level (easy/medium/hard): ").strip().lower()
    if level not in passwords:
        print("Invalid level. Defaulting to 'easy'.")
        level = "easy"
    target = random.choice(passwords[level])
    n = attempts[level]
    password_game(n,target)
    if input(f"\n Play again?(y/n)").strip().lower() == "n":
         break
    
print("Thank You!")  

     