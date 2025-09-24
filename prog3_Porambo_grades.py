###############################################################
## Author: Alex Porambo                                      ##
## Major: Computer Science                                   ##
## Creation Date: October 29th, 2024                         ##
## Due Date: November 1st, 2024                              ##
## Course: CS115-01                                          ##
## Professor Name: Professor Evan Simkanon                   ##
## Assignment: Project #3                                    ##
## Filename: prog3_Porambo_grades.py                         ##
## Purpose: This program allows a professor to enter the     ##
## number of students in their class and then a letter grade ## 
## for each student. It report the distribution of grades as ## 
## well as the overall class average.                        ##
###############################################################

#############################################################################
## Function name: get_user_info                                            ##
## Description: Asks user for number of grades and then to input the       ##
## letter grade. It then checks that input is valid, stores it in a list,  ##
## and returns the list.                                                   ##
## Parameters: N/A                                                         ##
## Return Value: grades_list                                               ##
#############################################################################

def get_user_info():
    grades_list = []
    valid_grades = ["A","B","C","D","F"]
    
    # Gets input on number of grades
    while True: 
        try:
            num_of_grades = int(input("Please enter number of class grades: "))
            if num_of_grades > 0: # Validates if user input is an integer larger than zero
                break
            else:
                print("Please enter a number larger than zero!")
        except ValueError: # Catches all non-integer values
            print("Please enter a valid integer")
            
    for grade in range(num_of_grades): # Continually asks user for a letter grade based on the number they previously inputed 
        while True:
            letter = input("Enter grade for student: ").upper()
            
            if letter in valid_grades: # takes input and validates that it is one of six letter grades
                grades_list.append(letter) 
                break 
            else:
                print("Invalid grade. Please enter a valid letter grade: ")
                
    return grades_list
                

#############################################################################
## Function name: count_letter_grades                                      ##
## Description: Retrieves the list of grades input from the user and a     ##
## a letter grade and counts the number of occurances within the list      ##
## Parameters: grades_list, letter                                         ##
## Return Value: count                                                     ##
#############################################################################

def count_letter_grades(grades_list, letter):
    count = 0
    
    for grade in grades_list: # Counts the instance of a letter grade and returns count
        if grade == letter:
            count += 1
    
    return count

#############################################################################
## Function name: calc_average                                             ##
## Description: Find the average by taking the count of each letter grade  ##
## and multiplying it by its quality point. It then calculates the         ##
## average quality points by dividing the total quality points by the      ##
## total number of grades.                                                 ##
## Parameters:                                                             ##
##     num_A: Number of A grades                                           ##
##     num_B: Number of B grades                                           ##
##     num_C: Number of C grades                                           ##
##     num_D: Number of D grades                                           ##
##     num_F: Number of F grades                                           ##
## Return Value: average                                                   ##
#############################################################################

def calc_average(num_A, num_B, num_C, num_D, num_F):

    # Multiplies each letter grade based on its quality point then adds them together to find total quality points 
    total_quality_points = (num_A * 4.0) + (num_B * 3.0) + (num_C * 2.0) + (num_D * 1.0) + (num_F * 0.0)
                          
    # Finds the total number of grades that were inputed by the user
    total_grades = num_A + num_B + num_C + num_D + num_F
    
    # Calculate and return the average quality points (numerical average)
    
    average = total_quality_points / total_grades
    
    return average

#############################################################################
## Function name: get_avg_letter_grade                                     ##
## Description: Takes the numeric class average and compares it to its     ##
## letter grade equivalent. The function returns the corresponding letter  ##
## grade based on the specified ranges.                                    ##
## Parameters:                                                             ##
##     num_average: The numeric average grade to be converted.             ##
## Return Value:                                                           ##
##     Return exactly one of the following: "A", "B", "C", "D", or "F".    ##
#############################################################################


def get_avg_letter_grade(num_average):
    if 4.0 >= num_average > 3.3:
        return 'A'
    elif 3.3 >= num_average > 2.7:
        return 'B'
    elif 2.7 >= num_average > 1.7:
        return 'C'
    elif 1.7 >= num_average > 1.1:
        return 'D'
    elif 1.1 >= num_average >= 0:
        return 'F'


if __name__ == "__main__":
    
    grades_list = get_user_info()
    num_average = calc_average(count_letter_grades(grades_list, "A"), count_letter_grades(grades_list, "B"),count_letter_grades(grades_list, "C"), count_letter_grades(grades_list, "D"), count_letter_grades(grades_list, "F"))
    letter_grade = get_avg_letter_grade(num_average)            
    
    print(f'Your class average is {num_average:.2f} ({letter_grade}).')
    print('The class distribution is below.')
    print(f"As: {count_letter_grades(grades_list, 'A')}")
    print(f"Bs: {count_letter_grades(grades_list, 'B')}")
    print(f"Cs: {count_letter_grades(grades_list, 'C')}")
    print(f"Ds: {count_letter_grades(grades_list, 'D')}")
    print(f"Fs: {count_letter_grades(grades_list, 'F')}")
         