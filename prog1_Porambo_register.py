##############################################################
## Author: Alex Porambo                                     ##
## Major: Computer Science                                  ##
## Creation Date: September 26th, 2024                      ##
## Due Date: September 26th, 2024                           ##
## Course: CS115-01                                         ##
## Professor Name: Professor Evan Shimkanon                 ##
## Assignment: Project #1                                   ##
## Filename: prog1_Porambo_register.py                      ##
## Purpose: This program will ask the user to ckeckout, the ##
## items in their cart, the price of each item, and make    ##
## a receipt                                                ##                  
##############################################################
item_name_list = []
item_price_list = []

s = 1  # Indicates the sale number for each checkout

menu_option = input("Enter a menu option (CHECKOUT, EXIT): ")
# Checks to make sure user input is either CHECKOUT or EXIT.
while (menu_option != 'CHECKOUT') and (menu_option != 'EXIT'):
    print('INVALID RESPONSE: Please respond with CHECKOUT or EXIT')
    menu_option = input("Enter a menu option (CHECKOUT, EXIT): ")

while menu_option == 'CHECKOUT':  # Main loop for each checkout session.
    i = 0  # Index placeholder
    n = 1  # Item number placeholder
    num_of_items = input("Enter how many items are in your cart: ")

    while True:  # Validating the number of items entered.
        try:
            num_of_items = int(num_of_items)
            if num_of_items > 0:
                break  # Valid response, exit loop
            else:
                print('INVALID RESPONSE: Number of items must be greater than 0.')
        except ValueError:  # Program did not recognize input as an integer.
            print('INVALID RESPONSE: Please enter a valid number.')
        
        # Prompt again until valid input
        num_of_items = input("Enter how many items are in your cart: ")

    # Loop through items and their price
    while i < num_of_items:  # Adding items and their prices.
        item_name = input(f"Enter item #{n}: ") #Asks for the name of price
        item_name_list.append(item_name)

        # Loop for price input and validation
        while True:  # Checking to make sure price is a float and 2 decimal places.
            try:
                item_price = float(input(f"Enter item #{n} price: $"))
                if round(item_price, 2) != item_price:  # Ensure price is to 2 decimal places.
                    print('INVALID RESPONSE: Please enter the price within 2 decimal places.')
                else:
                    item_price_list.append(item_price)
                    break
            except ValueError:  # User's input is not a valid float number.
                print('INVALID RESPONSE: Please enter a valid price.')

        i += 1  # Move to the next item
        n += 1  # Increment item number for display

    # Printing receipt
    print('--------------------------------------')
    print(f'| Sale #{s}                            |')
    print('--------------------------------------')
    s += 1  # Increment sale number for next customer
    
    # Reset placeholders
    i = 0
    n = 1
    
    # Display all items and prices
    while i < num_of_items:
        print(f"Item #{n}: {item_name_list[i]}, {item_price_list[i]:.2f}")
        i += 1
        n += 1

    # Calculate and display the total price
    total_price = sum(item_price_list)
    print(f"Total: ${total_price:.2f}")
    print()
    # Clear the item lists for the next customer
    item_name_list.clear()
    item_price_list.clear()

    # Ask for valid input from the user either CHECKOUT or EXIT.
    menu_option = input("Enter a menu option (CHECKOUT, EXIT): ")
    while menu_option != 'CHECKOUT' and menu_option != 'EXIT':
        print('INVALID RESPONSE: Please respond with CHECKOUT or EXIT')
        menu_option = input("Enter a menu option (CHECKOUT, EXIT): ")
