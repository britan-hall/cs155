# =============================================================
#
# Author : Britan Hall
# Class : OOP
# Date : 24 Feb 2025
# Purpose : Initiate Car Dealership Management System
#
# =============================================================

from Library.Loaders.dealershipLoader import open_dealership
from Library.Menus.welcomeMenu import show_welcome_menu
from Library.Menus.loginMenu import show_login_menu
from Library.Menus.mainMenu import show_main_menu

def main():

    dealership = open_dealership()

    if not dealership:
        print("❌ Could not open dealership. Exiting...")
        return

    show_welcome_menu()

    user = show_login_menu(dealership.user_list)
    if not user:
        print("❌ Login failed. Exiting...")
        return

    show_main_menu(dealership, user)

main()
