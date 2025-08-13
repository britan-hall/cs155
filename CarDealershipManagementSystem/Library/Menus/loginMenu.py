import openpyxl
from Library.errorLog import writetolog

def show_login_menu(user_dict, file_path='car_inventory.xlsx'):
    print("\n🔐 Login Menu")

    if not user_dict:
        print("❌ No users found. Check the user loader.")
        return None

    username = input("Username: ").strip()
    user = user_dict.get(username)

    if not user:
        print(f"❌ User '{username}' not found.")
        return None

    if user['status'].lower() != 'active':
        print(f"🚫 Account is currently '{user['status']}'. Please contact an administrator.")
        return None

    attempts = 3
    while attempts > 0:
        password = input("Password: ").strip()

        if password == user["password"]:
            print(f"\n✅ Welcome, {username}! Role: {user['role'].capitalize()}")
            return user
        else:
            attempts -= 1
            print(f"❌ Invalid password. Attempts left: {attempts}")

    print("🔒 Too many failed attempts. Account is now locked.")
    try:
        workbook = openpyxl.load_workbook(file_path)
        sheet = workbook["Passwords"]

        for row in sheet.iter_rows(min_row=2):
            if row[0].value == username:
                row[3].value = "Locked"
                break

        workbook.save(file_path)
        print("📄 Account status updated to 'Locked' in Excel.")
    except Exception as e:
        print("❌ Failed to update Excel file.")
        writetolog(e)

    return None
