#=============================================================
#
# Author : Britan Hall
# Class : OOP
# Date : 23 Jan 2025
# Purpose : To log into to the pizza shop
#
#=============================================================

from openpyxl.reader.excel import load_workbook

def login(input_username, input_password):

    # =============================================================
    #
    # Author : Britan Hall
    # Class : OOP
    # Date : 4 Feb 2025
    # Purpose : To log into the pizza shop
    #
    # =============================================================

    wb = load_workbook('Pizza.xlsx')
    ws = wb.active
    username = ws['K2'].value
    password = ws['L2'].value
    admin_username = ws['K3'].value
    admin_password = ws['L3'].value
    if input_username == username and input_password == password:
        wb.close()
        return 1
    elif input_username == admin_username and input_password == admin_password:
        wb.close()
        return 2
    else:
        wb.close()
        return 0

