#Playpig2.py
"""This program called that allows multiple players to compete in a modified
game of pig with te goal to reach 100 points or more in as few rolls
as possible."""

import random
def roll_2_dice():
    die1 = random.randrange(1,7)
    die2 = random.randrange(1,7)
    print(f"You rolled a {die1} and a {die2} for a total: {die1 + die2}")
    if die1 + die2 == 12:
        print("You rolled a 6 and a 6. Double sixes! Points earned: 24")
        die_total = 24
    elif die1 + die2 == 2:
        print("you rolled a 1 and 1. You lose.")
        die_total = 0
    else:
        die_total = die1 + die2
    return die_total

def play_pig():
    decision = input(str("Press Enter to roll or type STOP:"))
    decision = decision.upper()
    roll_list = []
    while decision != "STOP":
        if sum(roll_list) < 100:
            
            roll = [roll_2_dice()]
            if roll == [0]:
                roll_list = []
                break
            roll_list += roll
            print(sum(roll_list))
            if sum(roll_list) >= 100:
                print(f"Your total is {sum(roll_list)}. Your reached 100!")
                decision = "STOP"
            
            else: 
                decision = input(str("Press Enter to roll or type STOP:"))
                decision = decision.upper()
    return roll_list
           
        
    
score_list = []
len_list = []
play_list = []
print("Welcome to Playpig!")


player_amt = int(input("How many players?"))
player_count = 1
while player_amt < 2:
    player_amt = int(input("How many players?"))
    if player_amt < 2:
        print("Please enter 2 or more players!")
        
while player_count <= player_amt:
    play_list += [str(input(f"Enter player {player_count} name:"))]
    player_count += 1 
   
for players in range(len(play_list)):
    print(f"{play_list[players]}, its your turn!")
    score = play_pig()
    if score == []:
        score = [0]
        len_list += [100]
        score_list += score
    else:
        score_list += [score]
        len_list += [len(score)]
s_list = score_list
l_list = len_list
p_list = play_list

winner = 0

print("\nResults:")
while p_list != []:
    print(p_list[0], end = "")
    if s_list[0] == 0:
        print(":\tDid not win.")
    else:
        print(":\t", end = "")
        print(s_list[0])
    p_list = p_list[1:]
    s_list = s_list[1:]
win = min(l_list)
winner = l_list.index(min(l_list))
y = l_list.count(win)



if win == 100:
    print("There is no winner.")

if y >= 2:
    print("We have a tie!")
    print(f"The winner is {play_list[winner]} in {len_list[winner]} rolls")
    winner = l_list.index(min(l_list), winner + 1)
    print(f"The winner is {play_list[winner]} in {len_list[winner]} rolls")
else:
    print(f"The winner is {play_list[winner]} in {len_list[winner]} rolls")



    
    
    


    
    

    

   

