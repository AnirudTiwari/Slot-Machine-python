# Slot Machine 🎰

Built this during my first week of Python. Full casino experience with animated spins and real payout logic.

## One of my playthrough
*** The Slot Machines Welcomes You! ***  
******* Symbols: 🌹 🍒 🧨 💎 🩸 *******    
=======================================  
Enter your starting balance (Min. $500): 1000
How much would you like to bet? (Min. $100) : 200
HERE WE GOOOO!!!!
|| 🌹 | 🧨  | 🍒 ||

You Lost! 💔
******** Your balance is $800 *********
Do you want to play again? (Y/N) : n   

===========================================
******** Your balance is $800 *********
** Thank you for playing! See you soon! **
===========================================

## Features
- Min $500 balance, $100 min bet
- 10x payout for 3 matching symbols (jackpot!)
- 2x payout for any 2 matching symbols  
- Animated spinning effect (1 sec delays)
- Balance validation + input error handling
- Play again loop until broke or quit

## Tech I Used
- `random.choice()` + list comprehensions for spins
- `time.sleep()` + `flush=True` for animation
- Tuple unpacking: `bal, run = play_round(bal)`
- Nested input validation loops
