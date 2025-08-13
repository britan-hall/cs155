#=============================================================
#
# Author : Britan Hall
# Class : OOP
# Date : 22 Apr 2025
# Purpose : Handles user input validation
#
#=============================================================

def validate_make(make):
    if make and not isinstance(make, str):
        print("❌ Invalid make. Make should be a word.")
        return False
    return True

def validate_model(model):
    if model and not isinstance(model, str):
        print("❌ Invalid model. Model should be a non-empty string.")
        return False
    return True

def validate_year(year):
    if year and (not year.isdigit() or not (1900 <= int(year) <= 2025)):
        print("❌ Invalid year. Please enter a valid year between 1900 and 2025.")
        return False
    return True

def validate_car_type(car_type):
    valid_types = ["SUV", "Sedan", "Truck"]
    if car_type and car_type not in valid_types:
        print(f"❌ Invalid car type. Please choose from {', '.join(valid_types)}.")
        return False
    return True

def validate_price(price):
    if price:
        try:
            price = float(price)
            if price < 0:
                print("❌ Invalid price. Price should be a positive number.")
                return False
            return True
        except ValueError:
            print("❌ Invalid price. Please enter a valid number.")
            return False
    return True

def validate_min_max_price(min_price, max_price):
    if min_price and max_price and min_price > max_price:
        print("❌ Min price cannot be greater than max price.")
        return False
    return True

# Salesperson Validation Functions

def validate_name(name):
    if not name or not isinstance(name, str):
        print("❌ Invalid name. Name should be a non-empty string.")
        return False
    return True

def validate_employee_id(employee_id):
    if not employee_id.isdigit():
        print("❌ Invalid Employee ID. It should only contain numbers.")
        return False
    return True

def validate_cars_sold(cars_sold):
    if not cars_sold.isdigit() or int(cars_sold) < 0:
        print("❌ Invalid number of cars sold. It should be a non-negative integer.")
        return False
    return True

def validate_total_sales(total_sales):
    try:
        total_sales = float(total_sales)
        if total_sales < 0:
            print("❌ Invalid total sales amount. It should be a positive number.")
            return False
        return True
    except ValueError:
        print("❌ Invalid total sales amount. Please enter a valid number.")
        return False

def validate_commission(commission):
    try:
        commission = float(commission)
        if commission < 0:
            print("❌ Invalid commission. It should be a positive number.")
            return False
        return True
    except ValueError:
        print("❌ Invalid commission. Please enter a valid number.")
        return False

def validate_manager(manager):
    if manager.lower() not in ['yes', 'no']:
        print("❌ Invalid input. Please enter 'yes' or 'no' for manager status.")
        return False
    return True
