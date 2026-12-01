# profile.py
from user import users_db

def view_profile():
    print("\n--- 使用者資料查詢 ---")
    username = input("請輸入要查詢的帳號: ").strip()

    user = users_db.get(username)
    if user:
        info = user.to_dict()
        print("查詢結果：")
        print(f"  帳號：{info['username']}")
        print(f"  信箱：{info['email']}")
        print(f"  權限：{info['role']}")
    else:
        print(f"查無此帳號：'{username}'")