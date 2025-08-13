#=============================================================
#
# Author : Britan Hall
# Class : OOP
# Date : 24 Feb 2025
# Purpose : Reads data from the Excel file and creates Customer
#           objects from the Customer class in "customer.py"
#
#=============================================================

import openpyxl
from Library.Objects.customer import Customer
from Library.errorLog import writetolog

def load_customers():
    try:
        file_path = 'car_inventory.xlsx'
        workbook = openpyxl.load_workbook(file_path)
        sheet = workbook['Customers']
        print("✅ Customer data loaded successfully!")
    except Exception as e:
        print(f"❌ An error occurred loading customers: {e}")
        writetolog(e)
        return []

    customers = []
    for row in sheet.iter_rows(min_row=2, values_only=True):
        customer = Customer(*row)
        customers.append(customer)

    if not customers:
        print("❌ No customers loaded!")
    else:
        print(f"🧔 {len(customers)} customers created!")

    return customers