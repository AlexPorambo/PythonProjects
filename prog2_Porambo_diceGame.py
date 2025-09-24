##############################################################
## Author: Alex Porambo                                     ##
## Major: Computer Science                                  ##
## Creation Date: October 8, 2024                           ##
## Due Date: October 11, 2024                               ##
## Course: CS-115-01                                        ##
## Professor Name: Professor Evan Shimkanon                 ##
## Assignment: Project #2 - Poker Dice Game                 ##
## Filename: PoramboA(dicegame).py                          ##
## Purpose: This program will calculate the score from a    ##
## throw of five dice using user-defined functions          ##
##############################################################

#############################################################################
## Function name: find_high_score                                          ##
## Description: Retrieves the values from 6 user-defined functions         ##
## and then compares each value returning the highest value.               ##
## Parameters: values                                                      ##
## Return Value: high_score                                                ##
#############################################################################

def find_high_score (values):
    high_score = 0
    # Call the values of the user-defined function
    single = check_singles(dice)
    three = check_three_of_kind(dice)
    four = check_four_of_kind(dice)
    five = check_five_of_kind(dice)
    full = check_full_house(dice)
    straight = check_straight(dice)
    
    #Compares the values returning the highest as the user's score

    if (three > single) and (three > full):
        high_score = three
    elif (four > single):
        high_score = four
    elif (five > single):
        high_score = five
    elif (full > single) and (full > three):
        high_score = full
    elif (straight > single):
        high_score = straight
    else:
        high_score = single

    return high_score


#############################################################################
## Function name: check_singles                                            ##
## Description: Retrieves the 5 dice values that the user input and then   ##
## individually compares them looking for the highest value then returning ##
## it.                                                                     ##
## Parameters: dice                                                        ##
## Return Value: score                                                     ##
#############################################################################

def check_singles(dice): # Get high card value from list
    score = 0
   
    for roll in dice:
        if roll > score: # if the dice value is > than the current score the dice value becomes new score 
            score = roll
    return score

#############################################################################
## Function name: check_three_of_kind                                      ##
## Description: Checks if there are three of a kind and returns a score    ##
## of 30 if found.                                                         ##
## Parameters: dice                                                        ##
## Return Value: score                                                     ##
#############################################################################

def check_three_of_kind(dice): 
    score = 0
    
    for roll in dice:
        count = dice.count(roll)
        if count == 3:
            score = 30
            break
    return score

#############################################################################
## Function name: check_four_of_kind                                       ##
## Description: Checks if there are four of a kind and returns a score     ##
##  of 40 if found.                                                        ##
## Parameters: dice                                                        ##
## Return Value: score                                                     ##
#############################################################################

def check_four_of_kind(dice):
    score = 0

    for roll in dice: 
        count = dice.count(roll) #Counts the number of occurances of each roll
        if count == 4:
            score = 40
            break
    return score

#############################################################################
## Function name: check_five_of_kind                                       ##
## Description: Checks if there are five of a kind and returns a score     ##
## of 50 if found.                                                         ##
## Parameters: dice                                                        ##
## Return Value: score                                                     ##
#############################################################################

def check_five_of_kind(dice):
    score = 0

    for roll in dice:
        count = dice.count(roll)
        if count == 5:
            score = 50
            break
    return score

#############################################################################
## Function name: check_full_house                                         ##
## Description: Checks if the dice contain a full house (three of a kind   ##
## and a pair) and returns a score of 35 if found.                         ##
## Parameters: dice                                                        ##
## Return Value: score                                                     ##
#############################################################################

def check_full_house(dice):
    score = 0
    count = {} #Open dictionary to count number of occurances of each roll
    for roll in dice:
        if roll in count: #checks if the value is already in the count dictionary for each roll
            count[roll] += 1
        else:
            count[roll] = 1
            
    #Checking if full house      
    pair_of_3 = False
    pair_of_2 = False
    
    for count in count.values():
        if count == 3:
            pair_of_3 = True
        elif count == 2:
            pair_of_2 = True
    if pair_of_3 and pair_of_2: #if both cases are true the function with return score of 35
        score = 35

    return score

#############################################################################
## Function name: check_straight                                           ##
## Description: Checks if the dice form a straight (sequence of five)      ##
## and returns a score of 45 if found.                                     ##
## Parameters: dice                                                        ##
## Return Value: score                                                     ##
#############################################################################

def check_straight(dice):
    score = 0
    # Since the dice list is already in ascending order checking if it is in a sequence 
    if dice == [1, 2, 3, 4, 5] or dice == [2, 3, 4, 5, 6]:
        score = 45
    return score



if __name__ == '__main__':  # Do not modify
    # Fill array with five dice from input
    dice = [int(val) for val in input().split()]

    high_score = 0

    # Place dice in ascending order
    dice.sort()

    # Find high score and output
    high_score = find_high_score(dice)

    print(f'High score: { high_score }')
