import random

choices = ["rock", "paper", "scissors"]
player_choices = ["rock", "paper", "scissors"]
player_choices = input("Enter your choice (rock, paper, scissors): ").lower().strip()

while player_choices not in choices:
    player_choices = input("Invalid choice. Please pick again (\"rock\", \"paper\", \"scissors\"):").lower().strip()

computerchoices = random.choice(choices)
print(f"Computer chose: {computerchoices}")

if player_choices == computerchoices:
    print("It's a tie!")
elif player_choices == "rock":
    if computerchoices == "scissors":
        print("You win! Rock beats scissors.")
    else:
        print("You lose! Paper beats rock.")
elif player_choices == "paper":
    if computerchoices == "rock":
        print("You win! Paper beats rock.")
    else:
        print("You lose! Scissors beats paper.")
elif player_choices == "scissors":
    if computerchoices == "paper":
        print("You win! Scissors beats paper.")
    else:
        print("You lose! Rock beats scissors.")

