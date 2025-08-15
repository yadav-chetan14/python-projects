import math
import random

lower = int(input("Enter Lower number: "))
upper = int(input("Enter Upper number: "))

x = random.randint(lower, upper)
total_chances = math.ceil(math.log(upper - lower + 1, 2))

print(f"\n\tYou've only {total_chances} chances to guess the integer!\n")

count = 0
flag = False

while count < total_chances:
    count += 1
    guess = int(input("Guess a number: "))

    if guess == x:
        print(f"Congratulations you did it in {count} try!")
        flag = True
        break
    elif guess < x:
        print("You guessed too small!")
    else:
        print("You guessed too high!")

if not flag:
    print(f"\nThe number is {x}")
    print("\tBetter Luck Next time!")
