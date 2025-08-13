#=============================================================
#
# Author : Britan Hall
# Class : OOP
# Date : 24 Feb 2025
# Purpose : Reads username, password, role, and account status data from an Excel file
#
#=============================================================

import openpyxl
from Library.errorLog import writetolog

def load_users():
    file_path = 'car_inventory.xlsx'
    user_dict = {}

    try:
        workbook = openpyxl.load_workbook(file_path)
        user_sheet = workbook['Passwords']
        print("✅ User data loaded successfully!")

        for row in user_sheet.iter_rows(min_row=2, values_only=True):
            username, password, role, status = row
            if role not in ['user', 'admin']:
                print(f"❌ Invalid role '{role}' for user '{username}'. Must be 'user' or 'admin'.")
                continue

            user_dict[username] = {
                'password': password,
                'role': role,
                'status': status if status else 'Active'  # Default to 'Active' if missing
            }

        print(f"👥 {len(user_dict)} users loaded!")

    except FileNotFoundError:
        print(f"❌ Error: '{file_path}' not found!")
        writetolog(FileNotFoundError)
    except Exception as e:
        print(f"❌ An error occurred: {e}")
        writetolog(e)

    return user_dict
