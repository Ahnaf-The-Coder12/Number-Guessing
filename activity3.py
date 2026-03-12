import random

target = random.randint(1, 100)

while True:
    guess = int(input("Enter your guess (1-100): "))
    
    if guess == target:
        print("Congratulations! You guessed it right.")
        break
    elif guess > target:
        print("Your guess is higher than the original.")
    else:
        print("Your guess is smaller than the original.")