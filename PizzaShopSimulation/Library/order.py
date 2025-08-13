# =============================================================
#
# Author : Britan Hall
# Class : OOP
# Date : 6 Feb 2025
# Purpose : Ordering a pizza and calling necessary functions
#
# =============================================================

import os
from Library.pizza_menu import *
from Library.inventory import *
from Library.price import *
from Library.receipt import *
from Library.bank import *
from Library.pnl import *


def create_order():
    os.system('cls')

    name = input('Enter your name: ')
    phone_number = input('Enter your phone number: ')

    size_options = {1: "small", 2: "medium", 3: "large"}
    size_number = show_size_menu()
    size = size_options[size_number]

    topping_choices = {
        '1': "Pepperoni", '2': "Mushroom", '3': "Sausage", '4': "Onions",
        '5': "Green Pepper", '6': "Black Olives", '7': "Bacon", '8': "Extra Cheese",
        '9': "Pineapple", '10': "Jalapenos", '11': "Spinach", '12': "Anchovies", '13': "Chicken"
    }

    toppings = show_toppings_menu()

    # Convert selected topping numbers to their names
    topping_list = []
    for topping in toppings:
        if topping in topping_choices:
            topping_list.append(topping_choices[topping])

    # Update inventory
    subtract_inv(topping_list, size)

    # Get price
    price = calculate_price(topping_list, size)

    # Generate receipt
    generate_receipt(name, phone_number, price, size, topping_list)

    # Add payment to bank
    add_to(price)

    # Add Transaction to PnL
    log_transaction('Pizza Sale', price)
