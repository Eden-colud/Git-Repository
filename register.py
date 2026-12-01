# register.py
from user import User, users_db

def register_user():
    print("\n--- 使用者註冊 ---")
    username = input("請輸入帳號: ").strip()
    if not username:
        print("錯誤：帳號不可為空。")
        return
    if username in users_db:
        print("錯誤：此帳號已被註冊！")
        return

    password = input("請輸入密碼: ").strip()
    email = input("請輸入電子信箱: ").strip()

    new_user = User(username=username, password=password, email=email)
    users_db[username] = new_user
    print(f"成功：使用者 '{username}' 註冊完成！")