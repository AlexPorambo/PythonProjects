################################################################
## Author: Alex Porambo                                       ##
## Major: Computer Science                                    ##
## Creation Date: November 4th, 2024                          ##
## Due Date: November 8th, 2024                               ##
## Course: CS115-01                                           ##
## Professor Name: Professor Shimkanon                        ##
## Assignment: project #4                                     ##
## Filename: prog4_Porambo_dataViz.py                         ##
## Purpose: This program displays a table of user information ##
## as a table of data points and histogram to show data.      ##
################################################################

###############################################################################
## Function name: get_data_points                                            ##
## Description: Asks user for data points validates it is in the format      ##
## "string, int" and prompts user again if not. User will enter -1 when done.##
## Parameters: N/A                                                           ##
## Return Value: data_points                                                 ##
###############################################################################

def get_data_points():
    data_points = {} 
    
    while True:
        data = input("Enter a data point (-1 to stop input) \n")
        
        if data == "-1":
            break  # Exit the loop if the user enters "-1"
        
        # Check for errors in the data entry
        if "," not in data:
            print("Error: No comma in string.")
            continue  # Prompts user again
        
        # Split data by commas
        parts = data.split(",")
        
        if len(parts) != 2:
            print("Error: Too many commas in input.")
            continue  
        
        name, value = parts[0].strip(), parts[1].strip()  # Removes whitespace around entries
        
        if not value.isdigit():
            print("Error: Comma not followed by an integer.")
            continue
        
        # Convert value to an integer and store it in the dictionary
        data_points[name] = int(value)
        
        # Print the valid data point
        print(f"Data string: {name}")
        print(f"Data integer: {value}")
    
    return data_points

###################################################################################
## Function name: table_format                                                   ##
## Description: Takes all of the user's input (title, hearders, and data_points) ##
## and formats it into a neat and organized table for the user.                  ##
## Parameters: title, header1, header2, data_points                              ##
## Return Value: N/A                                                             ##
###################################################################################

def table_format(title, header1, header2, data_points):
    
    print(f"{title:>33}")
    print(f"{header1:<20}|{header2:>23}")
    print("-" * 44)
    
    for name, value in data_points.items():
        print(f"{name:<20}|{value:>23}")
        
###################################################################################
## Function name: histogram                                                      ##
## Description: Takes the user's string and integer input stored in data_points  ##
## and formats it into a neat and organized histogram for the user.              ##
## Parameters: data_points                                                       ##
## Return Value: N/A                                                             ##
###################################################################################
    
def histogram(data_points):
    print()
    for name, value in data_points.items():
        print(f"{name:>20} {'*' * value:}")
        

if __name__ =='__main__':
    user_title = input("Enter a title for the data: \n")
    print(f"You entered: {user_title}")
    
    column1_header = input("Enter the column 1 header: \n")
    print(f"You entered: {column1_header}")
    
    column2_header = input("Enter the column 2 header: \n")
    print(f"You entered: {column2_header}")
    
    data_points = get_data_points()
    table_format(user_title, column1_header, column2_header, data_points)
    histogram(data_points)