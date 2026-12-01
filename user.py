# user.py
# 模擬資料庫：以 username 為 key，儲存使用者詳細資訊
users_db = {}

class User:
    def __init__(self, username, password, email, role="member"):
        self.username = username
        self.password = password
        self.email = email
        self.role = role

    def to_dict(self):
        return {
            "username": self.username,
            "email": self.email,
            "role": self.role
        }