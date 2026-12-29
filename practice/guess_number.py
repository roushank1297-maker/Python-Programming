# Guess the number game
import random
def guessGame(a, b, actual_number):
    guess = int(input("Guess the number between {a} and {b}: ".format(a, b)))
    nguess = 1
    while guess != actual_number:
        if guess < actual_number:
            guess = int(input(f"Enter a bigger number\n"))
            nguess += 1
        else:
            guess = int(input(f"Enter a smaller number\n"))
            nguess += 1
    print(f"Congratulations! You guessed the number {actual_number} in {nguess} attempts.")
    return nguess

if __name__ == "__main__":
    a = int(input("Enter the value of a: "))
    b = int(input("Enter the value of b: "))
    actual_number = random.randint(a, b)
    print("player 1's turn\n")
    g1 = guessGame(a, b, actual_number)
    print(" player 2's turn\n")
    g2 = guessGame(a, b, actual_number)

    if g1 < g2:
        print("player 1 wins")
    elif g1 > g2:
        print("player 2 wins")
    else:
        print("It's a tie!")

    print("The number for player 1 was {actual_number} and for player 2 was {actual_number}".format(actual_number=actual_number))