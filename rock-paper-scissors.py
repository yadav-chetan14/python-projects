import random

while True:
    choice = int(input("1 - Rock\n2 - Paper\n3 - Scissors\nEnter your choice: "))
    while choice not in [1, 2, 3]:
        choice = int(input("Enter a valid choice (1-3): "))

    options = {1: "Rock", 2: "Paper", 3: "Scissors"}
    user = options[choice]
    comp = options[random.randint(1, 3)]

    print(f"You chose: {user}")
    print(f"Computer chose: {comp}")

    if user == comp:
        print("It's a tie!")
    elif (user == "Rock" and comp == "Scissors") or \
         (user == "Paper" and comp == "Rock") or \
         (user == "Scissors" and comp == "Paper"):
        print("You win!")
    else:
        print("Computer wins!")

    if input("Play again? (Y/N): ").lower() == 'n':
        break

print("Thanks for playing!")
