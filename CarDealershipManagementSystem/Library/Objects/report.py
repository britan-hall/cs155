#=============================================================
#
# Author : Britan Hall
# Class : OOP
# Date : 22 Apr 2025
# Purpose : Generates various reports for the dealership,
#           including sales, commission, and inventory reports.
#
#=============================================================

class Report:
    def __init__(self, dealership):
        self.dealership = dealership

    def top_salesperson(self):
        top_salesperson = None
        highest_commission = 0

        for salesperson in self.dealership.salesperson_list:
            if salesperson.commission > highest_commission:
                highest_commission = salesperson.commission
                top_salesperson = salesperson

        return top_salesperson, highest_commission

    def sales_report(self):
        sold_cars = [car for car in self.dealership.car_list if car.availability == "Sold"]
        total_sales = len(sold_cars)
        total_revenue = sum(car.price for car in sold_cars)

        print("="*40)
        print("📊 Sales Report")
        print("-" * 40)
        print(f"  Total cars sold:     {total_sales}")
        print(f"  Total revenue:       ${total_revenue:,.2f}")
        print("="*40)
        print()

    def commission_report(self):
        sold_cars = [car for car in self.dealership.car_list if car.availability == "Sold"]
        total_commissions = sum(car.price * .15 for car in sold_cars)
        manager_commissions = sum(car.price * .02 for car in sold_cars)
        top_salesperson, top_salesperson_commissions = self.top_salesperson()

        print("="*40)
        print("💰 Commission Report")
        print("-" * 40)
        print(f"  Total to salespeople:  ${total_commissions:,.2f}")
        print(f"  To sales manager:      ${manager_commissions:,.2f}")
        print()
        print("🏆 Top Salesperson")
        print("-" * 40)
        print(f"  Name:                 {top_salesperson.name}")
        print(f"  Commission:           ${top_salesperson_commissions:,.2f}")
        print("="*40)
        print()

    def inventory_report(self):
        available_cars = [car for car in self.dealership.car_list if car.availability == "Available"]
        sold_cars = [car for car in self.dealership.car_list if car.availability == "Sold"]
        total_inventory = len(self.dealership.car_list)
        available_count = len(available_cars)
        sold_count = len(sold_cars)

        print("="*40)
        print("🚗 Inventory Report")
        print("-" * 40)
        print(f"  Total inventory:     {total_inventory}")
        print(f"  Available cars:      {available_count}")
        print(f"  Sold cars:           {sold_count}")
        print("="*40)
        print()

    def generate_report(self):
        self.sales_report()
        self.commission_report()
        self.inventory_report()
