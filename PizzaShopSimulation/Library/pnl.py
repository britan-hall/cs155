#=============================================================
#
# Author : Britan Hall
# Class : OOP
# Date : 23 Jan 2025
# Purpose : To update the PnL in the pizza shop
#
#=============================================================

from openpyxl import load_workbook
from datetime import datetime

def log_transaction(product_type, price):

    # =============================================================
    #
    # Author : Britan Hall
    # Class : OOP
    # Date : 7 Feb 2025
    # Purpose : To log a transaction in the pizza shop
    #
    # =============================================================

    wb = load_workbook('Pizza.xlsx')
    ws = wb.active

    # Find the last row with data (using F row)
    last_row = 2
    while ws[f"F{last_row}"].value is not None:
        last_row += 1

    current_date = datetime.now().strftime('%Y-%m-%d %H:%M:%S')

    ws[f"F{last_row}"] = current_date
    ws[f"G{last_row}"] = product_type
    ws[f"H{last_row}"] = float(price)

    wb.save('Pizza.xlsx')
    wb.close()


def get_pnl():

    # =============================================================
    #
    # Author : Britan Hall
    # Class : OOP
    # Date : 7 Feb 2025
    # Purpose : To retrieve the PnL from the excel file
    #
    # =============================================================

    wb = load_workbook('Pizza.xlsx', data_only = True)
    ws = wb.active

    pnl = ws['I2'].value

    wb.close()

    return pnl


