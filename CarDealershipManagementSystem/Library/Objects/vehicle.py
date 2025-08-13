#=============================================================
#
# Author : Britan Hall
# Class : OOP
# Date : 24 Feb 2025
# Purpose : Vehicle Class for customer objects
#
#=============================================================

class Vehicle:
    def __init__(self, make, model, year, miles, color, vin, owners, price, availability, car_type,
                 salesperson_id="", customer_id=""):
        self.make = make
        self.model = model
        self.year = year
        self.miles = miles
        self.color = color
        self.vin = vin
        self.owners = owners
        self.price = price
        self.availability = availability
        self.car_type = car_type
        self.salesperson_id = salesperson_id
        self.customer_id = customer_id

    def display_info(self):
        status = "Available" if self.availability.lower() == "available" else "Sold"
        return (
            f"\n{self.year} {self.make} {self.model} ({self.color}) | {self.car_type}\n"
            f"Miles: {self.miles:,} | Owners: {self.owners} | Price: ${self.price:,.2f} | Status: {status}\n"
            f"VIN: {self.vin} | Salesperson ID: {self.salesperson_id or 'N/A'} | Customer ID: {self.customer_id or 'N/A'}"
        )

    def get_price(self, car_list, car_vin):
        for car in car_list:
            if car.vin == car_vin:
                return f"{self.price:,.2f}"

    def sell_car(self, salesperson_id, customer_id):
        self.availability = "Sold"
        self.salesperson_id = salesperson_id
        self.customer_id = customer_id


