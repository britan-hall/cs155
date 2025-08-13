#=============================================================
#
# Author : Britan Hall
# Class : OOP
# Date : 22 Apr 2025
# Purpose : Handles the search functionality for cars in the dealership,
#           allowing users to filter cars by various attributes such as make,
#           model, year, car type, and price.
#
#=============================================================

class Search:
    def __init__(self, cars):
        self.cars = cars

    def find(self, make=None, model=None, year=None, car_type=None, min_price=None, max_price=None):
        results = [car for car in self.cars if car.availability == "Available"]

        print(f"Initial results: {len(results)} cars available.")

        if make:
            results = [car for car in results if car.make.lower() == make.lower()]
            print(f"Filtered by make: {make}, found {len(results)} cars.")

        if model:
            results = [car for car in results if car.model.lower() == model.lower()]
            print(f"Filtered by model: {model}, found {len(results)} cars.")

        if year:
            results = [car for car in results if str(car.year) == str(year)]
            print(f"Filtered by year: {year}, found {len(results)} cars.")

        if car_type:
            results = [car for car in results if car.car_type.lower() == car_type.lower()]
            print(f"Filtered by car type: {car_type}, found {len(results)} cars.")

        if min_price is not None:
            results = [car for car in results if car.price >= min_price]
            print(f"Filtered by min price: {min_price}, found {len(results)} cars.")

        if max_price is not None:
            results = [car for car in results if car.price <= max_price]
            print(f"Filtered by max price: {max_price}, found {len(results)} cars.")

        return results

    def print_results(self, results):
        if not results:
            print("❌ No matching cars found.")
        else:
            print(f"\n🔍 Found {len(results)} matching car(s):")
            for car in results:
                print(f"\n{car.display_info()}")
