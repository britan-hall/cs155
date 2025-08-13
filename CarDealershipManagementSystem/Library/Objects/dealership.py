#=============================================================
#
# Author : Britan Hall
# Class : OOP
# Date : 24 Feb 2025
# Purpose : Dealership Class for all objects from different classes
#
#=============================================================

from Library.saveData import  save_data
from Library.Objects.report import Report


class Dealership:
    def __init__(self, car_list, customer_list, salesperson_list, user_list, manager_list):
        self.car_list = car_list
        self.customer_list = customer_list
        self.salesperson_list = salesperson_list
        self.user_list = user_list
        self.manager_list = manager_list

    def show_inventory(self):
        print("\n🚘 Dealership Inventory:")
        for car in self.car_list:
            print(car.display_info())

    def show_customers(self):
        print("\n👥 Customers:")
        for customer in self.customer_list:
            print(customer.display_info())

    def show_salespersons(self):
        car_list = self.car_list
        print("\n🧑‍💼 Salespeople:")
        for salesperson in self.salesperson_list:
            print(salesperson.display_info())
        for manager in self.manager_list:
            manager.display_manager_info(car_list)

    def sold_car(self, car_vin, salesperson_id=None, customer_id=None):
        for car in self.car_list:
            if str(car.vin) == str(car_vin):
                if car.availability == "Sold":
                    print("❌ Car is already sold!")
                    return
                else:
                    selected_car = car
                    selected_car.sell_car(salesperson_id, customer_id)
                    break
        else:
            print("❌ Car not found!")
            return

        for salesperson in self.salesperson_list:
            if salesperson.unique_id == salesperson_id:
                salesperson.sell_car(selected_car.price)
                selected_salesperson = salesperson
                break
        else:
            print("❌ Salesperson not found!")
            return

        for customer in self.customer_list:
            if customer.customer_id == customer_id:
                customer.buy_car()
                selected_customer = customer
                break
        else:
            print("❌ Customer not found!")
            return

        print("\n✅ Car Successfully Sold!")
        print("=" * 50)
        print("🚗 Car Details")
        print(selected_car.display_info())
        print("-" * 50)
        print("🧑‍💼 Salesperson Details")
        print(selected_salesperson.display_info())
        print("-" * 50)
        print("👤 Customer Details")
        print(selected_customer.display_info())
        print("=" * 50)

    def save_data(self):
        save_data(self.car_list, self.salesperson_list, self.customer_list)

    def generate_report(self):
        report = Report(self)
        report.generate_report()