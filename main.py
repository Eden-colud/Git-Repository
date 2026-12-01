# main.py
from register import register_user
from login import login_user
from profile import view_profile

def show_menu():
    print("\n=== 簡易使用者管理系統 ===")
    print("1. 使用者註冊")
    print("2. 使用者登入")
    print("3. 查詢使用者資料")
    print("0. 離開系統")

def main():
    while True:
        show_menu()
        choice = input("請選擇功能 (0-3): ").strip()
        if choice == "1":
            register_user()
        elif choice == "2":
            login_user()
        elif choice == "3":
            view_profile()
        elif choice == "0":
            print("感謝使用，再見！")
            break
        else:
            print("無效的選項，請重新輸入。")

if __name__ == "__main__":
    main()