import random
def get_user_choice():
    user_choice = str(input('enter your choice (rock, paper or scissors):')).lower()
    while user_choice not in ['rock', 'paper', 'scissors']:
        print('invalid choice .please enter rock, paper or scissors')
        user_choice = str(input('enter your choice (rock, paper or scissors):')).lower()
    return user_choice
def get_computer_choice():
    return random.choice(['rock', 'paper', 'scissors'])
def play_game():
    print('Welcome to Rock, Paper, Scissors!')
    user_choice = get_user_choice()
    computer_choice = get_computer_choice()
    print(f'you chose: {user_choice}')
    print(f'computer chose: {computer_choice}')
    result = determine_winner(user_choice, computer_choice)
    print(result)
def determine_winner(user_choice, computer_choice):
    if user_choice == computer_choice:
        return "It's a tie!"
    elif (user_choice == 'rock' and computer_choice == 'scissors') or \
         (user_choice == 'paper' and computer_choice == 'rock') or \
         (user_choice == 'scissors' and computer_choice == 'paper'):
        return 'You win!'
    else:
        return 'computer wins!'
if __name__ == '__main__':
    play_game()