#=============================================================
#
# Author : Britan Hall
# Class : OOP
# Date : 28 Jan 2025
# Purpose : To update the inventory in the pizza shop
#
#=============================================================


from openpyxl.reader.excel import load_workbook
from Library.pnl import log_transaction
from Library.bank import subtract_from

size_map = {'small': 'B2', 'medium': 'B3', 'large': 'B4'}

topping_map = {
        "Pepperoni": 'B5', "Mushrooms": 'B6', "Sausage": 'B7',
        "Onions": 'B8', "Green Peppers": 'B9', "Black Olives": 'B10',
        "Bacon": 'B11', "Extra Cheese": 'B12', "Pineapple": 'B13',
        "Jalapenos": 'B14', "Spinach": 'B15', "Anchovies": 'B16',
        "Chicken": 'B17'
    }


def subtract_inv(toppings, size):

    # =============================================================
    #
    #   Author : Britan Hall
    #    Class : OOP
    #     Date : 28 Jan 2025
    #  Purpose : To subtract toppings and base sizes from the
    #            inventory in the pizza shop
    #
    # =============================================================

    wb = load_workbook('Pizza.xlsx')
    ws = wb.active

    if size in size_map:
        cell = size_map[size]
        val = ws[cell].value
        ws[cell] = val - 1

    for topping in toppings:
        if topping in topping_map:
            cell = topping_map[topping]
            val = ws[cell].value
            ws[cell] = val - 1

    wb.save('Pizza.xlsx')
    wb.close()

def display_inv():

    # =============================================================
    #
    #   Author : Britan Hall
    #    Class : OOP
    #     Date : 6 Feb 2025
    #  Purpose : Displays the current inventory of the pizza shop
    #
    # =============================================================

    wb = load_workbook('Pizza.xlsx')
    ws = wb.active

    print("\nCurrent Inventory:")
    for topping, cell in topping_map.items():
        inventory_count = ws[cell].value
        print(f"{topping}: {inventory_count}")

    wb.save('Pizza.xlsx')
    wb.close()

def restock_inv():
    # =============================================================
    #
    #   Author : Britan Hall
    #    Class : OOP
    #     Date : 6 Feb 2025
    #  Purpose : Allows user to choose and add to the current
    #            inventory count of that item.
    #
    # =============================================================

    wb = load_workbook('Pizza.xlsx')
    ws = wb.active

    topping = input("Enter the topping/size base you want to update: ")

    if topping not in topping_map:
        print(f"Topping '{topping}' not found in inventory.")
        return
    amount_to_add = int(input(f"Enter the amount of {topping} to add: "))

    # If topping and amount are provided, update the inventory
    if topping and amount_to_add is not None:
        cell = topping_map[topping]
        current_count = ws[cell].value or 0
        new_count = current_count + amount_to_add
        ws[cell].value = new_count
        wb.save('Pizza.xlsx')
        print(f"Updated {topping}: {current_count} -> {new_count}")
        price = amount_to_add * -1.00

    log_transaction(f'{amount_to_add}x {topping} Restocked.', price)
    subtract_from(price)

    wb.close()