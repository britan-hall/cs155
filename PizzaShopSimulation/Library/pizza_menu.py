# =============================================================
#
# Author : Britan Hall
# Class : OOP
# Date : 6 Feb 2025
# Purpose : To display different menus to the user
#
# =============================================================

import csv

def show_size_menu():

    # =============================================================
    #
    # Author : Britan Hall
    # Class : OOP
    # Date : 6 Feb 2025
    # Purpose : To display the size options and return the users selection
    #
    # =============================================================

    filename = 'toppings.txt'
    counter = 1
    with open(filename, 'r') as file:
        csv_reader = csv.reader(file)
        for row in csv_reader:
            if counter > 3:
                break
            print(f"{counter} {row[0]} {row[1]}")
            counter += 1
    user_input = input("What size would you like?  ")
    if user_input == '1':
        return 1
    elif user_input == '2':
        return 2
    elif user_input == '3':
        return 3
    else:
        print("Invalid input, please try again")
        show_size_menu()

def show_toppings_menu():
    # =============================================================
    #
    # Author : Britan Hall
    # Class : OOP
    # Date : 6 Feb 2025
    # Purpose : To display different menus to the user
    #
    # =============================================================
    
    filename = 'toppings.txt'
    counter = 1
    with open(filename, 'r') as file:
        csv_reader = csv.reader(file)
        csv_reader.__next__()
        csv_reader.__next__()
        csv_reader.__next__()
        for row in csv_reader:
            print(f"{counter} {row[0]} {row[1]}")
            counter += 1
    user_input = input("What toppings would you like? (e.g. 1,3,4)  ")
    try:
        toppings = user_input.split(',')
        return toppings
    except ValueError:
        print("Invalid input, please try again")
        show_toppings_menu()