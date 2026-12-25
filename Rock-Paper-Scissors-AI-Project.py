import random
import time

def play_game():
    choices = ["rock", "paper", "scissors"]
    player_score = 0
    computer_score = 0

    print("Welcome to Rock, Paper, Scissors, Shoot!")
    print("Type 'rock', 'paper', or 'scissors' (or 'q' to quit).\n")

    while True:
        player = input("Your move: ").strip().lower()

        if player == 'q':
            break

        if player not in choices:
            print("Invalid choice. Please type rock, paper, or scissors.\n")
            continue

        # "Rock, Paper, Scissors, Shoot!" countdown
        for word in ["Rock...", "Paper...", "Scissors...", "SHOOT!"]:
            print(word)
            time.sleep(0.4)

        computer = random.choice(choices)
        print(f"\nYou chose: {player.capitalize()}")
        print(f"Computer chose: {computer.capitalize()}")

        # Determine the winner
        if player == computer:
            print("It's a tie!")
        elif (
            (player == "rock" and computer == "scissors") or
            (player == "paper" and computer == "rock") or
            (player == "scissors" and computer == "paper")
        ):
            print("You win this round!")
            player_score += 1
        else:
            print("Computer wins this round!")
            computer_score += 1

        print(f"Score -> You: {player_score} | Computer: {computer_score}\n")

    print("\nFinal Score:")
    print(f"You: {player_score} | Computer: {computer_score}")
    print("Thanks for playing!")

if __name__ == "__main__":
    play_game()