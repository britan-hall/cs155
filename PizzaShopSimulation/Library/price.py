# =============================================================
#
# Author : Britan Hall
# Class : OOP
# Date : 7 Feb 2025
# Purpose : To calculate a price for an order in the pizza shop
#
# =============================================================

from openpyxl import load_workbook

def calculate_price(toppings, size):
    wb = load_workbook('Pizza.xlsx')
    ws = wb.active

    size_map = {'small': 'B2', 'medium': 'B3', 'large': 'B4'}
    topping_map = {
        "Pepperoni": 'B5', "Mushroom": 'B6', "Sausage": 'B7',
        "Onions": 'B8', "Green Pepper": 'B9', "Black Olives": 'B10',
        "Bacon": 'B11', "Extra Cheese": 'B12', "Pineapple": 'B13',
        "Jalapenos": 'B14', "Spinach": 'B15', "Anchovies": 'B16',
        "Chicken": 'B17'
    }

    # Get the base price for the selected size
    if size in size_map:
        size_price_cell = size_map[size].replace('B', 'C')  # Move to column C
        size_price = ws[size_price_cell].value
    else:
        size_price = 0

    # Get the total price of selected toppings
    topping_price = 0
    for topping in toppings:
        if topping in topping_map:
            topping_price_cell = topping_map[topping].replace('B', 'C')  # Move to column C
            topping_price += ws[topping_price_cell].value or 0

    total_price = size_price + topping_price
    wb.close()
    return total_price
