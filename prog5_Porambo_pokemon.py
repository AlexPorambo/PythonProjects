import csv
##################################################################
## Author: Alex Porambo                                         ##
## Major: Computer Science                                      ##
## Creation Date: November 19th, 2024                           ##
## Due Date: November 22st, 2024                                ##
## Course: CS115-01                                             ##
## Professor Name: Professor Shimkanon                          ##
## Assignment: #5                                               ##
## Filename: prog5_Porambo_pokemon.py                           ##
## Purpose: This program takes in the pokemon.csv dataset       ##
## and sorts it based on the user's request. The user can       ##                 
## choose from sorting by character, attack, SP.Defense or form.##
##################################################################

###############################################################
## Function Name:     sortAlphabetical                       ##
## Description:       This function returns a list of        ##
##                    Pokemon sorted in alphabetical order   ##
## Parameters:        list: pokedex - the list of Pokemon    ##
## Return Value:      list: table - the sorted list          ##
## Notes:             Only the "name" element is required    ##
##                    for the "table" list                   ##
###############################################################
def sortAlphabetical(pokedex):
    pokedex = sorted(pokedex, key=lambda x: x[1]) # Sorts the list by index 1 (Pokemon names) of each entry
    
    table = []
    for i in range(len(pokedex)):
        table.append(pokedex[i][1]) # index 1 of each nested list is added to a new list and returned
   
    return table
    
    
###############################################################
## Function Name:     sortByAtk                              ##
## Description:       This function returns a list of        ##
##                    Pokemon sorted by the attack value     ##
## Parameters:        list: pokedex - the list of Pokemon    ##
## Return Value:      list: table - the sorted list          ##
## Notes:             A key-value pair is expected of        ##
##                    [Pokemon name, Attack value] in the    ##
##                    final list.                            ##
###############################################################
def sortByAtk(pokedex):
    
   
    for i in range(len(pokedex)): # Nested loop to sort pokedex manually by Attack value
        index = i 
        
        # Find the index of the smallest Attack value in the remaining list
        for p in range(i + 1, len(pokedex)):
            if int(pokedex[p][7]) < int(pokedex[index][7]): # Compare Attack values
                index = p # Updates to the index of the smallest value
                
        pokedex[i], pokedex[index] = pokedex[index], pokedex[i] # The current value is swapped with the smallest value found
        
        
    table = [] # New nested list with [Pokemon name, Attack value]
    
   
    for i in range(len(pokedex)):
        my_val = [] # list for [name, Attack value]
        my_val.append(pokedex[i][1]) 
        my_val.append(pokedex[i][7])
        
        table.append(my_val) # Append the list to the table list
    

    return table

###############################################################
## Function Name:     sortBySpDef                            ##
## Description:       This function returns a list of        ##
##                    Pokemon sorted by the spDef value      ##
## Parameters:        list: pokedex - the list of Pokemon    ##
## Return Value:      list: table - the sorted list          ##
## Notes:             A key-value pair is expected of        ##
##                    [Pokemon name, Sp.Def value] in the    ##
##                    final list.                            ##
###############################################################
def sortBySpDef(pokedex):
    
    # Find the index of the smallest SP Defense value in the remaining list
    for i in range(len(pokedex)): # Nested loop to sort pokedex manually by Special Defense value
        index = i 
        for p in range(i + 1, len(pokedex)):  
            if int(pokedex[p][10]) < int(pokedex[index][10]): # Compare Defense values
                index = p
                
        pokedex[i], pokedex[index] = pokedex[index], pokedex[i]
    
    table = [] # New nested list with [Pokemon name, SP Defense value]
    
    for i in range(len(pokedex)):
        my_val = [] # list for [name, SP Defense value]
        my_val.append(pokedex[i][1])
        my_val.append(pokedex[i][10])
        
        table.append(my_val)
    
    return table

###############################################################
## Function Name:     sortByForm                             ##
## Description:       This function returns a list of        ##
##                    Pokemon sorted in alphabetical order   ##
## Parameters:        list: pokedex - the list of Pokemon    ##
## Return Value:      list: table - the sorted list          ##
## Notes:             A key-value pair is expected of        ##
##                    [Pokemon name, Alternate form] in the  ##
##                    final list.                            ##
###############################################################
def sortByForm(pokedex):
    
    pokedex = sorted(pokedex, key=lambda x: x[1]) # Sorts the list by index 2 (Pokemon forms) of each entry
    
    table = [] # New nested list with [Pokemon name, Alternate form]
    
    for i in range(len(pokedex)):
        if pokedex[i][2] != " ": # Only append pokemon with an alternate form 
            my_val = [] # List for [name, Alt. Form]
            my_val.append(pokedex[i][1])
            my_val.append(pokedex[i][2])
            table.append(my_val)
        else: 
            continue
    
    return table
    
###############################################################
## Function Name:     main                                   ##
## Description:       Main function                          ##
## Parameters:        None                                   ##
## Return Value:      None                                   ##
###############################################################
if __name__ == '__main__':
    
    # -- DO NOT MODIFY -- #
    pokedex = []
    with open('pokemon.csv', mode ='r') as file:
        csvFile = csv.reader(file)
        next(csvFile)
        for line in csvFile:
            pokedex.append(line)
    # -- DO NOT MODIFY -- #
    
    # User Menu
    print("Pokedex Sorting Machine")
    user_opt = input("Please enter one of the following:\nPokemon \nAttack \nSP.Defense \nForms \nExit \n")
    
    while user_opt != 'Exit': # Continously prompt and execute until user enters "Exit"
        if user_opt == 'Pokemon':
            CHARACTER = sortAlphabetical(pokedex)
            print(CHARACTER)
            print()
            user_opt = input("Please enter one of the following:\nPokemon \nAttack \nSP.Defense \nForms \nExit \n") # Prompt for next user value

            
        elif user_opt == 'Attack':
            ATTACK = sortByAtk(pokedex)
            print(ATTACK)
            print()
            '''
            for name, value in attack:
                print(f'{name} - {value}')
            '''
            user_opt = input("Please enter one of the following:\nPokemon \nAttack \nSP.Defense \nForms \nExit \n")
        
        elif user_opt == 'SP.Defense':
            SPDEFENSE = sortBySpDef(pokedex)
            print(SPDEFENSE)
            print()
            
            user_opt = input("Please enter one of the following:\nPokemon \nAttack \nSP.Defense \nForms \nExit \n")

        elif user_opt == 'Forms':
            FORM = sortByForm(pokedex)
            print(FORM)
            print()
             
            user_opt = input("Please enter one of the following:\nPokemon \nAttack \nSP.Defense \nForms \nExit \n")

        else: # If user value not executed prompt them again
            user_opt = input("Please enter one of the following:\nPokemon \nAttack \nDefense \nForms \nExit \n")
