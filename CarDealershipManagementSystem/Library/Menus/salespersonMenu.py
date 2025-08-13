#=============================================================
#
# Author : Britan Hall
# Class : OOP
# Date : 25 Apr 2025
# Purpose : Manage salespeople - add, search, and delete
#
#=============================================================

from Library.Objects.salesperson import Salesperson
from Library.validation import validate_name, validate_employee_id, validate_cars_sold, validate_total_sales, validate_commission, validate_manager

def add_salesperson(salespeople_list):
    print("\n➕ Add New Salesperson")

    try:
        unique_id = int(input("Enter Unique ID (number only): ").strip())
    except ValueError:
        print("❌ Invalid ID. Please enter a valid number.")
        return

    if any(sp.unique_id == unique_id for sp in salespeople_list):
        print("❌ Salesperson with this Unique ID already exists.")
        return

    name = input("Enter Name: ").strip()
    if not validate_name(name):
        return

    employee_id = input("Enter Employee ID: ").strip()
    if not validate_employee_id(employee_id):
        return

    cars_sold = input("Enter number of cars sold: ").strip()
    if not validate_cars_sold(cars_sold):
        return
    cars_sold = int(cars_sold)

    total_sales = input("Enter total sales amount: ").strip()
    if not validate_total_sales(total_sales):
        return
    total_sales = float(total_sales)

    commission = input("Enter commission earned: ").strip()
    if not validate_commission(commission):
        return
    commission = float(commission)

    manager = input("Are they a Manager (Yes or No): ").strip()
    if not validate_manager(manager):
        return
    manager = manager.capitalize()

    new_sp = Salesperson(name, employee_id, cars_sold, total_sales, commission, unique_id, manager)
    salespeople_list.append(new_sp)
    print(f"✅ Salesperson {name} added successfully.")

def search_salesperson(salespeople_list):
    print("\n🔍 Search Salesperson by Unique ID")
    try:
        unique_id = int(input("Enter Salesperson Unique ID: ").strip())
    except ValueError:
        print("❌ Invalid ID. Please enter a number.")
        return

    sp = next((sp for sp in salespeople_list if sp.unique_id == unique_id), None)
    if sp:
        print("\n✅ Salesperson Found:")
        print(f"Name: {sp.name}")
        print(f"Employee ID: {sp.employee_id}")
        print(f"Cars Sold: {sp.cars_sold}")
        print(f"Total Sales: ${sp.total_sales:,.2f}")
        print(f"Commission: ${sp.commission:,.2f}")
        print(f"Manager: {'Yes' if sp.manager.lower() == 'yes' else 'No'}")
    else:
        print("❌ No salesperson with that Unique ID.")

def delete_salesperson(salespeople_list):
    print("\n🗑️ Delete Salesperson")
    try:
        unique_id = int(input("Enter Salesperson Unique ID to delete: ").strip())
    except ValueError:
        print("❌ Invalid ID. Please enter a number.")
        return

    for sp in salespeople_list:
        if sp.unique_id == unique_id:
            salespeople_list.remove(sp)
            print(f"✅ Salesperson with Unique ID {unique_id} removed.")
            return

    print("❌ No salesperson with that Unique ID found.")
