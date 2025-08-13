#=============================================================
#
# Author : Britan Hall
# Class : OOP
# Date : 23 Jan 2025
# Purpose : To show different menus in the pizza shop
#
#=============================================================

from Library.login import login
from Library.order import create_order
from Library.bank import get_balance
from Library.pnl import get_pnl
from Library.inventory import *

def start_menu():
    user_input = 1
    # =============================================================
    #
    # Author : Britan Hall
    # Class : OOP
    # Date : 6 Feb 2025
    # Purpose : To show the start menu in the pizza shop
    #
    # =============================================================

    counter = 1
    print(f"{counter} To Login")
    counter += 1
    print(f"{counter} To Quit")
    user_input = input("\nWhat would you like to do? ")
    if user_input == '1':
        username = str(input("\nEnter your username: "))
        password = str(input("Enter your password: "))
        login_opt = login(username, password)
        if login_opt == 1:
            user_menu()
        elif login_opt == 2:
            admin_menu()
        else:
            start_menu()
    elif user_input == '2':
        quit()
    else:
        print("Invalid input")
        start_menu()

def user_menu():

    # =============================================================
    #
    # Author : Britan Hall
    # Class : OOP
    # Date : 6 Feb 2025
    # Purpose : To show the user menu
    #
    # =============================================================

    print("\n############################")
    print("         User Menu          ")
    print("############################")
    print('1 Order a Pizza')
    print('2 Quit')
    user_input = 0
    user_input = input("What would you like to do? ")

    if user_input == '1':
        create_order()
        print('Your order has been created')
        input('\nPress Enter to continue...')
        user_menu()
    elif user_input == '2':
        quit()
    else:
        print("Invalid input")
        user_menu()


def admin_menu():

    # =============================================================
    #
    # Author : Britan Hall
    # Class : OOP
    # Date : 6 Feb 2025
    # Purpose : To show the user menu with added admin privileges
    #
    # =============================================================

    print("\n############################")
    print("         User Menu          ")
    print("############################")
    print('1 Order a Pizza')
    print('2 Quit')
    print("\n############################")
    print("      Admin Privileges      ")
    print("############################")
    print('a1 Show Bank')
    print('a2 Show Profit and Loss')
    print('a3 Show Inventory')
    print('a4 Restock Inventory')
    user_input = 0
    user_input = input("\nWhat would you like to do? ")

    if user_input == '1':
        create_order()
        print('Your order has been created')
        input('\nPress Enter to continue...')
        admin_menu()

    elif user_input == '2':
        quit()

    elif user_input == 'a1':
        balance = get_balance()
        print(f'Your Bank balance is {balance}')
        input('\nPress Enter to continue...')
        admin_menu()

    elif user_input == 'a2':
        pnl = get_pnl()
        print(f'Your PNL is {pnl}')
        input('\nPress Enter to continue...')
        admin_menu()

    elif user_input == 'a3':
        display_inv()
        input('\nPress Enter to continue...')
        admin_menu()

    elif user_input == 'a4':
        restock_inv()
        input('\nPress Enter to continue...')
        admin_menu()

    else:
        print("Invalid input")
        input('\nPress Enter to continue...')
        admin_menu()


