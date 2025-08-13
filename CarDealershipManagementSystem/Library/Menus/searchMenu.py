#=============================================================
#
# Author : Britan Hall
# Class : OOP
# Date : 22 Apr 2025
# Purpose : Displays a search menu to filter and search cars
#           based on user input, such as make, model, year,
#           price range, and car type.
#
#=============================================================

from Library.Objects.search import Search
from Library.errorLog import writetolog
from Library.validation import *

def show_search_menu(car_list):
    search = Search(car_list)

    print("\n🔍 Search Cars")

    make = input("Enter car make (or leave blank to skip): ").strip()
    model = input("Enter car model (or leave blank to skip): ").strip()
    year = input("Enter car year (or leave blank to skip): ").strip()
    car_type = input("Enter car type (or leave blank to skip): ").strip()
    min_price = input("Enter minimum price (or leave blank to skip): ").strip()
    max_price = input("Enter maximum price (or leave blank to skip): ").strip()

    # Validation
    if make and not validate_make(make):
        return
    if model and not validate_model(model):
        return
    if year and not validate_year(year):
        return
    if car_type and not validate_car_type(car_type):
        return
    if min_price and not validate_price(min_price):
        return
    if max_price and not validate_price(max_price):
        return
    if not validate_min_max_price(min_price, max_price):
        return

    try:
        min_price = float(min_price) if min_price else None
    except ValueError:
        print("❌ Invalid minimum price. Using default value.")
        writetolog("Invalid input for minimum price. Defaulting to None.")
        min_price = None

    try:
        max_price = float(max_price) if max_price else None
    except ValueError:
        print("❌ Invalid maximum price. Using default value.")
        writetolog("Invalid input for maximum price. Defaulting to None.")
        max_price = None

    try:
        year = int(year) if year else None
    except ValueError:
        print("❌ Invalid year. Using default value.")
        writetolog("Invalid input for year. Defaulting to None.")
        year = None

    results = search.find(make, model, year, car_type, min_price, max_price)

    search.print_results(results)

    repeat_search = input("\nWould you like to perform another search? (y/n): ").lower()
    while repeat_search == 'y':
        show_search_menu(car_list)
        break
