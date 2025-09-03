import re
import os
import hmac
import hashlib
from typing import Tuple, Dict, Any, List


EMAIL_RE = re.compile(
    r"^[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}$"
)

USERNAME_RE = re.compile(r"^[A-Za-z]+$")  # 英字のみ（大文字小文字可）


def _hash_password(password: str, *, salt: bytes | None = None) -> tuple[bytes, bytes]:
    """
    PBKDF2-HMAC(SHA256)でパスワードをハッシュ化。
    戻り値: (salt, hash)
    """
    if salt is None:
        salt = os.urandom(16)
    dk = hashlib.pbkdf2_hmac("sha256", password.encode("utf-8"), salt, 120_000)
    return salt, dk


def _verify_password(password: str, salt: bytes, pwd_hash: bytes) -> bool:
    test = hashlib.pbkdf2_hmac("sha256", password.encode("utf-8"), salt, 120_000)
    return hmac.compare_digest(test, pwd_hash)


class UserManager:
    """
    メモリ上の簡易ユーザー管理。
    注意: 実運用ではDB等を使用してください。
    """
    def __init__(self):
        # key は正規化した username（小文字）
        self.users: Dict[str, Dict[str, Any]] = {}

    def register(self, username: str, display_name: str, email: str, password: str) -> Tuple[str, bool]:
        # 必須チェック
        if not username or not display_name or not email or not password:
            return "すべての項目を入力してください", False

        # アカウント名は英字のみ
        if not USERNAME_RE.fullmatch(username):
            return "アカウント名は英字のみで入力してください", False

        # メールの形式
        if not EMAIL_RE.fullmatch(email):
            return "メールアドレスの形式が正しくありません", False

        # パスワード強度（例: 8文字以上）
        if len(password) < 8:
            return "パスワードは8文字以上で入力してください", False

        key = username.lower()

        # アカウント名重複（大文字小文字の差異を吸収）
        if key in self.users:
            return "このアカウント名はすでに使われています", False

        # メール重複
        if any(u["email"].lower() == email.lower() for u in self.users.values()):
            return "このメールアドレスはすでに使用されています", False

        salt, pwd_hash = _hash_password(password)

        self.users[key] = {
            "username_original": username,  # 表示用に元の大文字小文字を保持
            "display_name": display_name,
            "email": email,
            "salt": salt,
            "password_hash": pwd_hash,
        }
        return "登録成功", True

    def authenticate(self, username: str, password: str) -> bool:
        """簡易ログイン検証（UIでは使用していませんが将来用）"""
        if not username or not password:
            return False
        user = self.users.get(username.lower())
        if not user:
            return False
        return _verify_password(password, user["salt"], user["password_hash"])

    def search(self, display_name_part: str) -> str:
        """表示名の部分一致（大文字小文字無視）"""
        if not display_name_part:
            return "該当なし"

        q = display_name_part.lower()
        results: List[str] = []
        for key, info in self.users.items():
            if q in info["display_name"].lower():
                results.append(f"{info['display_name']} ({info['username_original']})")

        return "\n".join(results) if results else "該当なし"

    def list_all(self) -> str:
        if not self.users:
            return "登録ユーザーなし"

        # 表示名でソート
        items = sorted(
            (f"{info['display_name']} ({info['username_original']})" for info in self.users.values()),
            key=lambda s: s.lower()
        )
        return "\n".join(items)
