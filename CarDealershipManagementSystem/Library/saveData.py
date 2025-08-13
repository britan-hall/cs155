import openpyxl
from Library.errorLog import writetolog

def save_data(car_list, salesperson_list, customer_list, file_path='car_inventory.xlsx'):
    try:
        workbook = openpyxl.load_workbook(file_path)

        # Save Cars
        cars_sheet = workbook['Cars']
        for row in cars_sheet.iter_rows(min_row=2, max_row=cars_sheet.max_row):
            for cell in row:
                cell.value = None
        for i, car in enumerate(car_list, start=2):
            cars_sheet[f"A{i}"] = car.make
            cars_sheet[f"B{i}"] = car.model
            cars_sheet[f"C{i}"] = car.year
            cars_sheet[f"D{i}"] = car.miles
            cars_sheet[f"E{i}"] = car.color
            cars_sheet[f"F{i}"] = car.vin
            cars_sheet[f"G{i}"] = car.owners
            cars_sheet[f"H{i}"] = car.price
            cars_sheet[f"I{i}"] = car.availability
            cars_sheet[f"J{i}"] = car.car_type
            cars_sheet[f"K{i}"] = car.salesperson_id
            cars_sheet[f"L{i}"] = car.customer_id

        # Save Salespeople
        salespeople_sheet = workbook['SalesPeople']
        for row in salespeople_sheet.iter_rows(min_row=2, max_row=salespeople_sheet.max_row):
            for cell in row:
                cell.value = None
        for i, salesperson in enumerate(salesperson_list, start=2):
            salespeople_sheet[f"A{i}"] = salesperson.name
            salespeople_sheet[f"B{i}"] = salesperson.employee_id
            salespeople_sheet[f"C{i}"] = salesperson.cars_sold
            salespeople_sheet[f"D{i}"] = salesperson.total_sales
            salespeople_sheet[f"E{i}"] = salesperson.commission
            salespeople_sheet[f"F{i}"] = 'Yes' if salesperson.manager else 'No'
            salespeople_sheet[f"G{i}"] = salesperson.unique_id

        # Save Customers
        customers_sheet = workbook['Customers']
        for row in customers_sheet.iter_rows(min_row=2, max_row=customers_sheet.max_row):
            for cell in row:
                cell.value = None
        for i, customer in enumerate(customer_list, start=2):
            customers_sheet[f"A{i}"] = customer.name
            customers_sheet[f"B{i}"] = customer.email
            customers_sheet[f"C{i}"] = customer.phone
            customers_sheet[f"D{i}"] = customer.address
            customers_sheet[f"E{i}"] = customer.cars_purchased

        # Save the file
        workbook.save(file_path)
        print("✅ All instances saved to Excel successfully!")

    except Exception as e:
        print(f"❌ Error saving instances: {e}")
        writetolog(e)
