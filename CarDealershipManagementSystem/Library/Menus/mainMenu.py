#=============================================================
#
# Author : Britan Hall
# Class : OOP
# Date : 22 Apr 2025
# Purpose : Displays the main menu for the dealership system.
#           Allows users to view inventory, search for cars,
#           and perform admin operations like selling cars and generating reports.
#
#=============================================================

from Library.Menus.searchMenu import show_search_menu
from Library.Menus.inventoryMenu import *
from Library.errorLog import writetolog
from Library.Menus.salespersonMenu import *
from Library.Menus.accountMenu import *


def get_user_choice():
    try:
        choice = int(input("Choose an option: "))
        if choice < 0 or choice > 9:
            raise ValueError
        return choice
    except ValueError:
        print("❌ Invalid option. Please enter a number between 0 and 8.")
        writetolog("Invalid input: User entered a value outside the allowed range (0-8).")  # ✅ Log the error
        return None


def show_main_menu(dealership, user):
    role = user.get('role', 'guest')

    while True:
        print("\n📋 Main Menu")
        print("1. View Inventory")
        print("2. Search Cars")

        if role == 'admin':
            print("\n🛠️ Admin Options")
            print("3. Manage Employees")
            print("4. Search Customers")
            print("5. Sell a Car")
            print("6. Generate Report")
            print("7. Manage Inventory")
            print("8. Manage User Accounts")
            print("9. Save Data")

        print("0. Exit")

        choice = get_user_choice()
        if choice is None:
            continue

        if choice == 1:
            dealership.show_inventory()
        elif choice == 2:
            show_search_menu(dealership.car_list)
        elif choice == 3 and role == 'admin':
            manage_salespeople(dealership, dealership.salesperson_list)
        elif choice == 4 and role == 'admin':
            dealership.show_salespersons()
        elif choice == 5 and role == 'admin':
            sell_car_menu(dealership)
        elif choice == 6 and role == 'admin':
            dealership.generate_report()
        elif choice == 7 and role == 'admin':
            inventory_menu(dealership)
        elif choice == 8 and role == 'admin':
            manage_account_status()
        elif choice == 9 and role == 'admin':
            dealership.save_data()
            print("✅ Data saved successfully!")
        elif choice == 0:
            print("👋 Exiting the system. Goodbye!")
            break
        else:
            print("❌ Invalid option. Please choose a valid option.")


def manage_salespeople(dealership, salespeople_list):
    while True:
        print("\n👥 Salesperson Menu")
        print("1. Add Salesperson")
        print("2. Search Salesperson")
        print("3. Delete Salesperson")
        print("4. Display Employees")
        print("0. Return to Main Menu")

        choice = input("Choose an option: ").strip()

        if choice == "1":
            add_salesperson(salespeople_list)
        elif choice == "2":
            search_salesperson(salespeople_list)
        elif choice == "3":
            delete_salesperson(salespeople_list)
        elif choice == "4":
            dealership.show_salespersons()
        elif choice == "0":
            break
        else:
            print("❌ Invalid option.")


def sell_car_menu(dealership):
    vin = input("Enter VIN of car to sell: ")
    cust_id = int(input("Enter Customer ID: "))
    sales_id = int(input("Enter Salesperson ID: "))
    dealership.sold_car(vin, cust_id, sales_id)


def inventory_menu(dealership):
    print("\n📦 Inventory Management")
    print("1. Add Vehicle to Inventory")
    print("2. Update Vehicle Information")
    print("3. Delete Vehicle from Inventory")

    user_choice = get_user_choice()
    if user_choice == 1:
        add_car(dealership.car_list)
    elif user_choice == 2:
        update_car(dealership.car_list)
    elif user_choice == 3:
        delete_car(dealership.car_list)
    else:
        print("❌ Invalid option. Please enter a number between 1 and 3.")
        inventory_menu()


