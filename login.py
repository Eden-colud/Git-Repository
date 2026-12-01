# login.py
from user import users_db

def login_user():
    print("\n--- 使用者登入 ---")
    username = input("請輸入帳號: ").strip()
    password = input("請輸入密碼: ").strip()

    user = users_db.get(username)
    if user and user.password == password:
        print(f"登入成功！歡迎回來，{user.username} ({user.role})。")
        return user
    else:
        print("登入失敗：帳號不存在或密碼錯誤。")
        return None