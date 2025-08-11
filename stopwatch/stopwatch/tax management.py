MAX_LINES = 3
MAX_BET = 20000
MIN_BET = 1

def deposit():
    while True:
        amount = input("Enter deposit amount: $")
        if amount.isdigit():
            amount = int(amount)
            if amount > 0:
                print(f"Deposited ${amount}.")
                return amount
            else:
                print("Amount must be greater than 0.")
        else:
            print("Please enter a valid number.")

def get_number_lines():
    while True:
        lines = input(f"Enter the number of lines to bet on (1-{MAX_LINES}): ")
        if lines.isdigit():
            lines = int(lines)
            if 1 <= lines <= MAX_LINES:
                return lines
            else:
                print("Enter a valid number of lines.")
        else:
            print("Please enter a number.")

def get_bet():
    while True:
        bet = input("Enter the bet amount per line: $")
        if bet.isdigit():
            bet = int(bet)
            if MIN_BET <= bet <= MAX_BET:
                return bet
            else:
                print(f"Bet must be between ${MIN_BET} and ${MAX_BET}. Please try again.")
        else:
            print("Please enter a number.")

def main():
    balance = deposit()
    lines = get_number_lines()
    bet = get_bet()
    total_bet = bet * lines
    while True:
        if total_bet > balance:
            print("You do not have enough balance to place this bet.")
            break
        line_word = "line" if lines == 1 else "lines"
        print(f"you are betting ${bet} on {lines} {line_word}. Total bet is equal to: ${total_bet}")
        balance -= total_bet
        print(f"your new balance is ${balance}")
        play_again = input("Do you want to play again? (yes/no):").strip().lower()
        if play_again != 'yes':
            print("Thank you for playing!")
            break
        lines = get_number_lines()
        bet = get_bet()
        total_bet = bet * lines
        if total_bet > balance:
            print("You do not have enough balance to place this bet.")
            break
        print(f"you are betting ${bet} on {lines} line. Total bet is equal to: ${total_bet}")
        
        balance -= total_bet
        
            