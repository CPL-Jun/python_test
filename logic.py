# logic.py

import re

class UserManager:
    def __init__(self):
        self.users = {}
        self._current_user = None  # 追加：現在ログイン中の username（なければ None）

    def register(self, username, display_name, email, password):
        if not username or not display_name or not email or not password:
            return "すべての項目を入力してください", False
        
        if not re.fullmatch(r'[A-Za-z]+', username):
            return "アカウント名は英字のみで入力してください", False
        
        if username in self.users:
            return "このアカウント名はすでに使われています", False
        
        self.users[username] = {
            'display_name': display_name,
            'email': email,
            # 既存のまま：平文パスワードを保存（後でハッシュ化に差し替え可能）
            'password': password
        }
        return "登録成功", True

    def search(self, display_name):
        results = [f"{info['display_name']} ({username})"
                   for username, info in self.users.items()
                   if display_name in info['display_name']]
        return "\n".join(results) if results else "該当なし"

    def list_all(self):
        if not self.users:
            return "登録ユーザーなし"
        return "\n".join([f"{info['display_name']} ({username})"
                          for username, info in self.users.items()])

    # --- ここから追加 ---

    def authenticate(self, username: str, password: str):
        """
        ログイン判定。成功時は現在ユーザーをセット。
        将来パスワードをハッシュ化した場合でも、ここだけ差し替えればUIは変更不要です。
        """
        if not username or not password:
            return "アカウント名とパスワードを入力してください", False

        user = self.users.get(username)
        if not user:
            return "アカウントが見つかりません", False

        # 平文比較（ハッシュ化したらここを書き換え）
        if user.get('password') == password:
            self._current_user = username
            return "ログイン成功", True
        else:
            return "パスワードが正しくありません", False

    def logout(self):
        """ログアウト"""
        self._current_user = None

    def is_authenticated(self) -> bool:
        """ログイン状態かどうか"""
        return self._current_user is not None

    def current_user(self):
        """現在のユーザー情報を返す（未ログイン時は None）"""
        if not self._current_user:
            return None
        info = self.users.get(self._current_user)
        if not info:
            return None
        # 表示用の最小情報
        return {
            "username": self._current_user,
            "display_name": info.get("display_name"),
            "email": info.get("email"),
        }
