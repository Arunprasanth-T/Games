import random

# Track win streaks and game rounds
win_streak = 0  
round_count = 0  

def get_choices():
    global round_count  
    options = ["Stone", "Paper", "Scissors"]
    
    while True:  # Keep asking until the user enters a correct choice
        round_count += 1  # Count how many rounds have been played

        # Modify input prompt based on round count
        if round_count < 3:
            prompt_text = "Enter your choice ('Stone', 'Paper', 'Scissors'): "
        elif round_count >= 10:
            prompt_text = "Enter your choice ('Stone', 'Paper', 'Scissors' or 'Exit' to exit): "
        else:
            prompt_text = "Enter your choice ('Stone', 'Paper', 'Scissors'): "

        player_choice = input(prompt_text).capitalize()

        if player_choice == "Exit":  # Exit option
            confirm_exit = input("Are you sure you want to exit the game? (yes/no): ").lower()
            if confirm_exit == "yes":
                print("Thanks for playing! See you next time. 😊")
                exit()  # Exit the game
            else:
                # Encourage the player to keep playing
                encouragement_quotes = [
                    "Don't give up! You can do it! 🔥",
                    "Keep going, you're doing great! 💪",
                    "Champions never quit! Try again! 🏆",
                    "Every loss brings you closer to victory! 🏅"
                ]
                print(random.choice(encouragement_quotes))
                continue  # Continue the game

        if player_choice in options:  # Valid input
            computer_choice = random.choice(options)
            return {"player": player_choice, "computer": computer_choice}
        else:
            print("❌ Invalid choice! Please type 'Stone', 'Paper', or 'Scissors'.")

def check_win(player, computer):
    global win_streak  

    if player == computer:
        win_streak = 0  # Reset streak on a tie
        return "🤝 It's a Tie! Try again."
    
    elif (player == "Stone" and computer == "Scissors") or \
         (player == "Paper" and computer == "Stone") or \
         (player == "Scissors" and computer == "Paper"):
        win_streak += 1  # Increase streak on win
        if win_streak >= 3:
            return "🎉 You Win! 🏆 Amazing streak of 3+ wins! Keep going! 🚀"
        return "🎉 You Win! Keep up the good work! 💪"
    
    else:
        win_streak = 0  # Reset streak on loss
        return random.choice([
            "😢 You Lose! Don't give up, try again! 🔥",
            "🙃 Tough luck! You can win the next one! 💪",
            "😟 Oops! But champions never quit! Go again! 🏆",
            "🤖 Computer got lucky! Show it who's boss next round! 😏"
        ])

# ✅ Continuous game loop with exit confirmation
print("Hei hi !!!, Lets play a funny Game. Its name called Stone-Paper-Scissors\n\n")

while True:
    choices = get_choices()
    player = choices["player"]
    computer = choices["computer"]

    print(f"\n🖥️ Computer choice: {computer} \n🧑 Your choice: {player}")

    result = check_win(player, computer)
    print(result + "\n")
