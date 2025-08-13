#=============================================================
#
# Author : Britan Hall
# Class : OOP
# Date : 23 Jan 2025
# Purpose : To update the bank in the pizza shop
#============================================================
from openpyxl.reader.excel import load_workbook
from Library.error_log import writetoerrorlog

def add_to(money):

    # =============================================================
    #
    # Author : Britan Hall
    # Class : OOP
    # Date : 30 Jan 2025
    # Purpose : To add to the bank in the pizza shop
    #
    # =============================================================

    try:
        wb = load_workbook('Pizza.xlsx')
        ws = wb.active
        val = ws['R2'].value
        if isinstance(val, float):
            val = val + money
            ws['R2'] = val
            wb.save('Pizza.xlsx')
        wb.close()
    except ValueError as err:
        print('Error')
        writetoerrorlog(f'Function add_to failed: {err}')

def subtract_from(money):

    # =============================================================
    #
    # Author : Britan Hall
    # Class : OOP
    # Date : 30 Jan 2025
    # Purpose : To subtract the bank in the pizza shop
    #
    # =============================================================

    try:
        wb = load_workbook('Pizza.xlsx')
        ws = wb.active
        val = ws['R2'].value
        if isinstance(val, int):
            val = val - money
            ws['R2'] = val
            wb.save('Pizza.xlsx')
        wb.close()
    except ValueError as err:
        print('Error')
        writetoerrorlog(f'Function add_to failed: {err}')

def get_balance():

    # =============================================================
    #
    # Author : Britan Hall
    # Class : OOP
    # Date : 6 Feb 2025
    # Purpose : To retrieve the bank account balance
    #
    # =============================================================

    try:
        wb = load_workbook('Pizza.xlsx')
        ws = wb.active
        val = ws['R2'].value
        formatted_number = "{:,.2f}".format(val)
        return formatted_number
    except Exception as e:
        writetoerrorlog(f'Function get_balance failed: {e}')