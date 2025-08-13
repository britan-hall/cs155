# =============================================================
#
# Author : Britan Hall
# Class : OOP
# Date : 24 Feb 2025
# Purpose : Reads data from the Excel file and creates Salesperson
#           or Manager objects depending on the "Manager" field
#
# =============================================================

import openpyxl
from Library.errorLog import writetolog
from Library.Objects.salesperson import Salesperson, Manager


def load_salespeople():
    file_path = 'car_inventory.xlsx'
    salespeople_list = []
    manager_list = []

    try:
        workbook = openpyxl.load_workbook(file_path)
        sales_sheet = workbook['SalesPeople']
        print("✅ Salesperson data loaded successfully!")

        for row in sales_sheet.iter_rows(min_row=2, values_only=True):
            *data, is_manager = row

            if is_manager == "Yes":
                salesperson = Manager(*data, manager="Yes")
                manager_list.append(salesperson)
            else:
                salesperson = Salesperson(*data, manager="No")

            salespeople_list.append(salesperson)


    except FileNotFoundError:
        print(f"❌ Error: '{file_path}' not found!")
        writetolog(FileNotFoundError)
    except Exception as e:
        print(f"❌ An error occurred: {e}")
        writetolog(e)

    if not salespeople_list:
        print("❌ No salespeople loaded!")
    else:
        print(f"🧑‍💼 {len(salespeople_list)} salespeople created!")

    return salespeople_list, manager_list
