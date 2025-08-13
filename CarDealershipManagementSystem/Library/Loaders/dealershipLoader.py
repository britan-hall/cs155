#=============================================================
#
# Author : Britan Hall
# Class : OOP
# Date : 24 Feb 2025
# Purpose : Creates one dealership object that manages and
#           communicates with all the created objects.
#
#=============================================================

from Library.Objects.dealership import Dealership
from Library.Loaders.carLoader import load_cars
from Library.Loaders.salespersonLoader import load_salespeople
from Library.Loaders.customerLoader import load_customers
from Library.Loaders.userLoader import load_users
from Library.errorLog import writetolog

def open_dealership():
    print("\n📂 Loading data...")
    try:
        car_list = load_cars()  # Loads cars
        customer_list = load_customers()  # Loads customers
        salesperson_list, manager_list = load_salespeople()  # Loads salespeople
        user_dict = load_users()  # Loads users (username, password, role)

        if not car_list:
            print("❌ No cars loaded!")
        if not customer_list:
            print("❌ No customers loaded!")
        if not salesperson_list:
            print("❌ No salespeople loaded!")
        if not user_dict:
            print("❌ No users loaded!")

        if not (car_list and customer_list and salesperson_list and user_dict):
            raise Exception('❌ Failed to load all dealership data.')

        print("✅ Dealership opened successfully!")

        dealership = Dealership(car_list, customer_list, salesperson_list, user_dict, manager_list)

        return dealership

    except Exception as e:
        print(f"❌ Failed to open dealership: {e}")
        writetolog(e)
        return None
