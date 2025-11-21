import random

while True:

    num = random.randint(1, 50)
    guesses = 0

    for i in range(1, 6):
        print("Enter your guess no.", i)
        guess = int(input())
        guesses += 1

        if guess == num:
            print("Your guess is correct")
            break
        elif guess > num:
            print("Your guess is high")
        elif guess < num:
            print("Your guess is low")

    if guess == num:
        print("**********CONGRATULATIONS**********")

    print("The number was", num)
    print("You used", guesses, "guesses.")

    again = input("Do you want to play again? (y/n): ")
    if again.lower() != 'y':
        break
