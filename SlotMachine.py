import random
import time
running = True

print("=======================================")
print("*** The Slot Machines Welcomes You! ***")
print("******* Symbols: 🌹 🍒 🧨 💎 🩸 *******")
print("=======================================")

bal = int(input("Enter your starting balance (Min. $500): "))
while bal < 500:
    print("Balance has to be at least $500 in order to play")
    bal = int(input("Enter your starting balance (Min. $500): "))

symbols = ("🌹", "🍒", "🧨", "💎", "🩸")

def spin_row(symbols):
    return [random.choice(symbols) for _ in range(3)]

def print_row(rows):
    print("|", end="") 
    for row in rows:
        time.sleep(1)
        print(f"| {row} ", end="", flush = True)
        time.sleep(1)
    print("||")
    print()

def get_payout(bal, bet, rows):
    r1, r2, r3 = rows
    if r1 == r2 == r3:
        print("JACKPOT! 💰")
        bal += 10*bet
    elif r1 == r2 or r2 == r3 or r1 == r3:
        print("Nice win! 🎉")
        bal += 2*bet
    else:
        print("You Lost! 💔")
        bal -= bet
    return bal

def play_round(bal, symbols):
    bet = int(input("How much would you like to bet? (Min. $100) : "))
    while bet < 100:
        print("Minimum bet allowed is $100")
        bet = int(input("How much would you like to bet? (Min. $100) : "))
    while bet > bal:
        print("Insufficient balance.")
        bet = int(input("How much would you like to bet? (Min. $100) : "))
    print("HERE WE GOOOO!!!!")
    rows = spin_row(symbols)
    print_row(rows)
    bal = get_payout(bal, bet, rows)
    print(f"******** Your balance is ${bal} *********")
    run = input("Do you want to play again? (Y/N) : ")
    return bal, run

while running:
    bal, run = play_round(bal, symbols)
    while run.lower() == "y":
        bal, run = play_round(bal, symbols)
    print()
    print("===========================================")
    print(f"******** Your balance is ${bal} *********")
    print("** Thank you for playing! See you soon! **")
    print("===========================================")
    running = False