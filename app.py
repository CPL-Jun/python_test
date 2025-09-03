import tkinter as tk
from window import UserWindow
from logic import UserManager


def main():
    root = tk.Tk()

    # macOS で見た目を多少合わせたい場合はテーマ設定（任意）
    try:
        import tkinter.ttk as ttk
        style = ttk.Style()
        # 使用可能なテーマ: style.theme_names()
        # デフォルトで問題なければこの行は不要です
        # style.theme_use("clam")
    except Exception:
        pass

    logic = UserManager()
    app = UserWindow(root, logic)
    root.mainloop()


if __name__ == "__main__":
    main()
