from random import randrange

print("Guess the random number in 5 tries (integers only)!")
print()

choice = "y"

while choice == "y":
    # random number 0 to 10
    random_number = randrange(0, 10)

    counter = 0

    while counter < 5:
        counter = counter + 1

        guess = int(input("Guess #" + str(counter) + ". Enter your next guess: "))

        if guess == random_number:
            print("You guessed the random number: ", guess)
            print("It took you", counter, "tries")
            break

        if counter == 5:
            print("Sorry, You lose! The number was:", random_number)
        else:
            print("Sorry that is incorrect, please try again")
            print()

    # y or n only
    choice = input("Would you like to play again (y/n): ").lower()
    while choice != "y" and choice != "n":
        print("Please enter y or n.")
        choice = input("Would you like to play again (y/n): ").lower()

    print()

print("Completed by, David Hidalgo")