#=============================================================
#
# Author : Britan Hall
# Class : OOP
# Date : 24 Feb 2025
# Purpose : Salesperson Class for salesperson objects
#
#=============================================================


class Salesperson:
    def __init__(self, name, employee_id, cars_sold, total_sales, commission, unique_id, manager):
        self.name = name
        self.employee_id = employee_id
        self.cars_sold = cars_sold
        self.total_sales = total_sales
        self.commission = commission
        self.unique_id = unique_id
        self.manager = manager

    def display_info(self):
        return (
            f"\n{self.name} | ID: {self.unique_id} | Employee ID: {self.employee_id}\n"
            f"Cars Sold: {self.cars_sold} | Total Sales: ${self.total_sales:,.2f} | Commission: ${self.commission:,.2f}"
        )

    def sell_car(self, price):
        self.cars_sold += 1
        self.total_sales += price
        self.commission += price * 0.15


class Manager(Salesperson):
    def __init__(self, name, employee_id, cars_sold, total_sales, commission, unique_id, manager):
        super().__init__(name, employee_id, cars_sold, total_sales, commission, unique_id, manager)

    def sell_car(self, car_price):
        self.commission = (car_price * .02) + self.commission

    def display_manager_info(self, car_list):
        for car in car_list:
            if car.salesperson_id:
                manager_commission = car.price * 0.02

        print (
            f"\n{'=' * 50}\n"
            f"🧑‍💼 Manager: {self.name}\n"
            f"{'-' * 50}\n"
            f"🆔 Unique ID     : {self.unique_id}\n"
            f"📋 Employee ID  : {self.employee_id}\n"
            f"🚗 Cars Sold    : {self.cars_sold}\n"
            f"💰 Total Sales  : ${self.total_sales:,.2f}\n"
            f"💼 Commission    : ${self.commission:,.2f}\n"
            f"🏆 Manager Bonus : ${manager_commission:,.2f}\n"
            f"{'=' * 50}"
        )
