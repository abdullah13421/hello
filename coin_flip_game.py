import random

def coin_flip_game():
    print("Quick Coin Flip Game!")
    print("Guess: heads or tails?")
    
    # Get user guess
    guess = input("Your guess: ").strip().lower()
    if guess not in ["heads", "tails"]:
        print("Invalid guess. Please enter 'heads' or 'tails'.")
        return
    
    # Flip the coin
    result = random.choice(["heads", "tails"])
    print(f"The coin landed on: {result}")
    
    if guess == result:
        print("You win!")
    else:
        print("You lose. Try again!")

# Run the game
coin_flip_game()