from tkinter import *
from tkinter import ttk, messagebox


class UserWindow:
    def __init__(self, root, logic):
        self.root = root
        self.logic = logic
        self.root.title("ユーザー登録")
        self.root.geometry("420x500")

        self.text_username = StringVar()
        self.text_display = StringVar()
        self.text_email = StringVar()
        self.text_password = StringVar()
        self.text_search = StringVar()
        self.var_show_pw = BooleanVar(value=False)

        self.build_screen_a()
        self.build_screen_b()
        self.show_screen_a()

    def build_screen_a(self):
        self.screen_a = ttk.Frame(self.root, padding=10)

        # アカウント名
        ttk.Label(self.screen_a, text="アカウント名（英字のみ）").pack(anchor="w", pady=(0, 4))
        ttk.Entry(self.screen_a, textvariable=self.text_username).pack(fill="x")

        # 表示名
        ttk.Label(self.screen_a, text="表示名").pack(anchor="w", pady=(10, 4))
        ttk.Entry(self.screen_a, textvariable=self.text_display).pack(fill="x")

        # メール
        ttk.Label(self.screen_a, text="メールアドレス").pack(anchor="w", pady=(10, 4))
        ttk.Entry(self.screen_a, textvariable=self.text_email).pack(fill="x")

        # パスワード
        ttk.Label(self.screen_a, text="パスワード（8文字以上）").pack(anchor="w", pady=(10, 4))
        self.entry_password = ttk.Entry(self.screen_a, textvariable=self.text_password, show="*")
        self.entry_password.pack(fill="x")

        # パスワード表示切替
        chk = ttk.Checkbutton(
            self.screen_a,
            text="パスワードを表示",
            variable=self.var_show_pw,
            command=self.toggle_password
        )
        chk.pack(anchor="w", pady=(6, 0))

        # ボタン群
        btn_frame = ttk.Frame(self.screen_a)
        btn_frame.pack(pady=14)
        ttk.Button(btn_frame, text="登録", command=self.on_register).pack(side="left", padx=5)
        ttk.Button(btn_frame, text="クリア", command=self.on_clear).pack(side="left", padx=5)
        ttk.Button(btn_frame, text="参照", command=self.show_screen_b).pack(side="left", padx=5)
        ttk.Button(btn_frame, text="終了", command=self.root.quit).pack(side="left", padx=5)

    def build_screen_b(self):
        self.screen_b = ttk.Frame(self.root, padding=10)

        ttk.Label(self.screen_b, text="ユーザー検索画面").pack(pady=(0, 8))
        entry = ttk.Entry(self.screen_b, textvariable=self.text_search)
        entry.pack(fill="x")
        entry.bind("<Return>", lambda e: self.on_search())

        ttk.Button(self.screen_b, text="検索", command=self.on_search).pack(pady=5)
        ttk.Button(self.screen_b, text="一覧表示", command=self.on_list_all).pack(pady=2)
        ttk.Button(self.screen_b, text="戻る", command=self.show_screen_a).pack(pady=8)

        self.output_text = Text(self.screen_b, height=14)
        self.output_text.pack(fill="both", expand=True, pady=(6, 0))

    def toggle_password(self):
        self.entry_password.config(show="" if self.var_show_pw.get() else "*")

    def show_screen_a(self):
        self.screen_b.pack_forget()
        self.screen_a.pack(fill="both", expand=True)

    def show_screen_b(self):
        self.screen_a.pack_forget()
        self.screen_b.pack(fill="both", expand=True)
        self.output_text.delete("1.0", END)

    def on_register(self):
        username = self.text_username.get().strip()
        disp = self.text_display.get().strip()
        email = self.text_email.get().strip()
        pw = self.text_password.get().strip()

        message, success = self.logic.register(username, disp, email, pw)
        if success:
            messagebox.showinfo("成功", message)
            self.on_clear()
        else:
            messagebox.showwarning("エラー", message)

    def on_clear(self):
        self.text_username.set("")
        self.text_display.set("")
        self.text_email.set("")
        self.text_password.set("")
        self.var_show_pw.set(False)
        self.toggle_password()

    def on_search(self):
        disp = self.text_search.get().strip()
        result = self.logic.search(disp)
        self.output_text.delete("1.0", END)
        self.output_text.insert(END, result)

    def on_list_all(self):
        result = self.logic.list_all()
        self.output_text.delete("1.0", END)
        self.output_text.insert(END, result)
