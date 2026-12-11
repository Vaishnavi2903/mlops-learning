from random import randint

secret_number = randint(0,20)    #hardcoded secret number
guess_number = None
attempts = 0 #count the number of tries

while guess_number != secret_number:
    guess_number = int(input("Guess the number: "))    #Asking users to guess the secret number
    attempts += 1
    if guess_number < secret_number:
        print("too low!")
    elif guess_number > secret_number:
        print("too high!")
print(f"You got it in {attempts}th try!")
