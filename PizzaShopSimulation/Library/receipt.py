#=============================================================
#
# Author : Britan Hall
# Class : OOP
# Date : 23 Jan 2025
# Purpose : To generate a receipt in the pizza shop
#
#=============================================================

import datetime

def generate_receipt(name, phone, price, size, toppings):

    topping_str = ''
    for topping in toppings:
        topping_str += f"{topping}, "

    now = datetime.datetime.now()
    formatted_date = now.strftime("%Y-%m-%d")
    formatted_time = now.strftime("%H-%M-%S")

    receipt_name = f'Library/Receipts/{name}_{phone}_{formatted_date}_{formatted_time}'
    receipt = open(f'{receipt_name}.txt', 'w')

    # Format receipt
    receipt.write(f'Customer Name: {name}\n')
    receipt.write(f'Customer Number: {phone}\n')
    receipt.write(f'Customer Size: {size}\n')
    receipt.write(f'Customer Toppings: {topping_str}\n')
    receipt.write(f'Total: {price}\n')
