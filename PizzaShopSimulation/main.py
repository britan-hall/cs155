#=============================================================
#
# Author : Britan Hall
# Class : OOP
# Date : 7 Feb 2025
# Purpose : Initiate Pizza Shop Simulation
#
#=============================================================

from Library.user_menus import start_menu
from Library.error_log import writetoerrorlog

try:
    start_menu()

except Exception as e:
    writetoerrorlog(f"Failed to start program: {e}")
