#=============================================================
#
# Author : Britan Hall
# Class : OOP
# Date : 24 Feb 2025
# Purpose : Customer Class for customer objects
#
#=============================================================

class Customer:

    def __init__(self, name, email, phone, address, cars_purchased, customer_id):
        self.name = name
        self.email = email
        self.phone = phone
        self.address = address
        self.cars_purchased = cars_purchased
        self.customer_id = customer_id

    def display_info(self):
        return (
            f"\n{self.name} | ID: {self.customer_id}\n"
            f"Email: {self.email} | Phone: {self.phone}\n"
            f"Address: {self.address} | Cars Purchased: {self.cars_purchased}"
        )

    def buy_car(self):
        self.cars_purchased += 1

