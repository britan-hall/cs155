#=============================================================
#
# Author : Britan Hall
# Class : OOP
# Date : 24 Feb 2025
# Purpose : Allows updates to account status
#
#=============================================================

import openpyxl

def manage_account_status(file_path='car_inventory.xlsx'):
    try:
        workbook = openpyxl.load_workbook(file_path)
        sheet = workbook["Passwords"]

        username = input("Enter username to modify status: ").strip()
        found = False

        for row in sheet.iter_rows(min_row=2):
            if row[0].value == username:
                found = True
                print(f"👤 Current Status of '{username}': {row[3].value}")
                new_status = input("Enter new status (Active, Locked, etc.): ").strip().capitalize()
                row[3].value = new_status
                workbook.save(file_path)
                print(f"✅ Status of '{username}' updated to '{new_status}'")
                break

        if not found:
            print(f"❌ Username '{username}' not found in the sheet.")

    except Exception as e:
        print(f"❌ Failed to update account status: {e}")
