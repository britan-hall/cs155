#=============================================================
#
# Author : Britan Hall
# Class : OOP
# Date : 25 Apr 2025
# Purpose : Allows users to add, update, or delete Car objects
#           from the dealership's inventory (car_list).
#
#=============================================================

from Library.validation import validate_year, validate_price
from Library.Objects.vehicle import Vehicle

def add_car(car_list):
    print("\n🚗 Add New Car to Inventory")

    vin = input("Enter VIN: ").strip()
    if any(car.vin == vin for car in car_list):
        print("❌ A car with this VIN already exists.")
        return

    make = input("Enter Make: ").strip()
    model = input("Enter Model: ").strip()

    year_input = input("Enter Year: ").strip()
    if not validate_year(year_input):
        return
    year = int(year_input)

    miles_input = input("Enter Mileage: ").strip()
    if not miles_input.isdigit():
        print("❌ Invalid mileage.")
        return
    miles = int(miles_input)

    color = input("Enter Color: ").strip()

    owners_input = input("Enter Number of Previous Owners: ").strip()
    if not owners_input.isdigit():
        print("❌ Invalid number of owners.")
        return
    owners = int(owners_input)

    car_type = input("Enter Car Type: ").strip()

    price_input = input("Enter Price: ").strip()
    if not validate_price(price_input):
        return
    price = float(price_input)

    availability = "Available"

    new_car = Vehicle(make, model, year, miles, color, vin, owners, price, availability, car_type)
    car_list.append(new_car)
    print(f"✅ {make} {model} ({year}) added to inventory.")

def update_car(car_list):
    print("\n✏️ Update Car Information")
    vin = input("Enter VIN of the car to update: ").strip()

    car = next((c for c in car_list if c.vin == vin), None)
    if not car:
        print("❌ Car not found.")
        return

    print("Leave field blank to keep current value.")
    car.make = input(f"Enter new make ({car.make}): ").strip() or car.make
    car.model = input(f"Enter new model ({car.model}): ").strip() or car.model

    year_input = input(f"Enter new year ({car.year}): ").strip()
    if year_input:
        if not validate_year(year_input):
            return
        car.year = int(year_input)

    miles_input = input(f"Enter new mileage ({car.miles}): ").strip()
    if miles_input:
        if not miles_input.isdigit():
            print("❌ Invalid mileage.")
            return
        car.miles = int(miles_input)

    car.color = input(f"Enter new color ({car.color}): ").strip() or car.color

    owners_input = input(f"Enter number of previous owners ({car.owners}): ").strip()
    if owners_input:
        if not owners_input.isdigit():
            print("❌ Invalid number of owners.")
            return
        car.owners = int(owners_input)

    car.car_type = input(f"Enter new car type ({car.car_type}): ").strip() or car.car_type

    price_input = input(f"Enter new price ({car.price}): ").strip()
    if price_input:
        if not validate_price(price_input):
            return
        car.price = float(price_input)

    car.availability = input(f"Enter availability ({car.availability}): ").strip() or car.availability

    print("✅ Car updated successfully.")

def delete_car(car_list):
    print("\n🗑️ Delete Car From Inventory")
    vin = input("Enter VIN of car to delete: ").strip()

    for car in car_list:
        if car.vin == vin:
            car_list.remove(car)
            print("✅ Car removed from inventory.")
            return
    print("❌ Car with that VIN not found.")
