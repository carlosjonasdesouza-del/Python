import random

secret_number = random.randint(1, 100)

attempts = 0
right = False

print("Welcome to the guessing game!")
print("Guess a number between 1 and 100.")

while not right:
    guess = int(input("Type a number: "))
    attempts += 1

    if guess < secret_number:
        print("The number is GREATER than that.")
    elif guess > secret_number:
        print("The number is LESS than that.")
    else:
        right = True
        print(f"Congratulations! You've got it right in {attempts} attempts.")