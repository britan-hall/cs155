#=============================================================
#
# Author : Britan Hall
# Class : OOP
# Date : 24 Feb 2025
# Purpose : Reads data from the Excel file and creates Vehicle
#           objects from the Vehicle class in "vehicle.py"
#
#=============================================================

import openpyxl
from Library.Objects.vehicle import Vehicle
from Library.errorLog import writetolog

def load_cars():
    file_path = 'car_inventory.xlsx'
    car_list = []

    try:
        workbook = openpyxl.load_workbook(file_path)
        cars_sheet = workbook['Cars']
        print("✅ Car data loaded successfully!")

        for row in cars_sheet.iter_rows(min_row=2, values_only=True):
            car = Vehicle(*row)
            car_list.append(car)

        print(f"🚘 {len(car_list)} cars created!")

    except FileNotFoundError:
        print(f"❌ Error: '{file_path}' not found!")
        writetolog(FileNotFoundError)
    except Exception as e:
        print(f"❌ An error occurred: {e}")
        writetolog(e)

    return car_list
