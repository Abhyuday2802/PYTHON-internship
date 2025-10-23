import random

def get_user_choice():
    choices = ['rock', 'paper', 'scissor']
    while True:
        user_input = input("Choose rock, paper, or scissor: ").strip().lower()
        if user_input in choices:
            return user_input
        print("Invalid choice. Please try again.")

def get_computer_choice():
    return random.choice(['rock', 'paper', 'scissor'])

def determine_winner(user, computer):
    if user == computer:
        return "tie"
    elif (user == 'rock' and computer == 'scissor') or \
         (user == 'scissor' and computer == 'paper') or \
         (user == 'paper' and computer == 'rock'):
        return "win"
    else:
        return "lose"

def main():
    print("----Welcome to Rock, Paper & Scissor!----")
    user_score = 0
    computer_score = 0
    round_num = 1

    while True:
        print(f"\n--- Round {round_num} ---")
        user_choice = get_user_choice()
        computer_choice = get_computer_choice()
        print(f"You chose: {user_choice}")
        print(f"Computer chose: {computer_choice}")

        result = determine_winner(user_choice, computer_choice)
        if result == "win":
            print("You win this round!")
            user_score += 1
        elif result == "lose":
            print("You lose this round!")
            computer_score += 1
        else:
            print("It's a tie!")

        print(f"Score - Your: {user_score} | Computer: {computer_score}")

        play_again = input("Wanna Play another round? (yes/no): ").strip().lower()
        if play_again != 'yes':
            print("----Thanks for playing!----")
            break
        round_num += 1

if __name__ == "__main__":
    main()