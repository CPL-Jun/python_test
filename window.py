# window.py
from tkinter import *
from tkinter import ttk, messagebox

class UserWindow:
    def __init__(self, root, logic):
        self.root = root
        self.logic = logic
        self.root.title("ユーザー登録")
        self.root.geometry("420x540")

        # 追加：ヘッダ部（ログイン状態の表示）
        self.header = ttk.Frame(self.root, padding=(10, 6))
        self.header.pack(fill="x")
        self.label_status = ttk.Label(self.header, text="未ログイン")
        self.label_status.pack(side="left")
        self.btn_logout = ttk.Button(self.header, text="ログアウト", command=self.on_logout)
        self.btn_logout.pack(side="right")
        self.btn_logout.state(["disabled"])  # 未ログイン時は無効

        # 既存
        self.text_username = StringVar()
        self.text_display = StringVar()
        self.text_email = StringVar()
        self.text_password = StringVar()
        self.text_search = StringVar()

        # 追加：ログイン画面用
        self.login_username = StringVar()
        self.login_password = StringVar()

        self.build_screen_a()
        self.build_screen_b()
        self.build_screen_c()  # 追加：ログイン画面
        self.show_screen_a()

    def build_screen_a(self):
        self.screen_a = ttk.Frame(self.root, padding=10)

        ttk.Label(self.screen_a, text='アカウント名（英字のみ）').pack(anchor='w', pady=(0, 4))
        ttk.Entry(self.screen_a, textvariable=self.text_username).pack(fill='x')

        ttk.Label(self.screen_a, text='表示名').pack(anchor='w', pady=(10, 4))
        ttk.Entry(self.screen_a, textvariable=self.text_display).pack(fill='x')

        ttk.Label(self.screen_a, text='メールアドレス').pack(anchor='w', pady=(10, 4))
        ttk.Entry(self.screen_a, textvariable=self.text_email).pack(fill='x')

        ttk.Label(self.screen_a, text='パスワード').pack(anchor='w', pady=(10, 4))
        ttk.Entry(self.screen_a, textvariable=self.text_password, show='*').pack(fill='x')

        button_frame = ttk.Frame(self.screen_a)
        button_frame.pack(pady=12)
        ttk.Button(button_frame, text='登録', command=self.on_register).pack(side='left', padx=5)
        ttk.Button(button_frame, text='クリア', command=self.on_clear).pack(side='left', padx=5)
        ttk.Button(button_frame, text='参照', command=self.show_screen_b).pack(side='left', padx=5)
        ttk.Button(button_frame, text='ログイン', command=self.show_screen_c).pack(side='left', padx=5)
        ttk.Button(button_frame, text='終了', command=self.root.quit).pack(side='left', padx=5)

    def build_screen_b(self):
        self.screen_b = ttk.Frame(self.root, padding=10)

        ttk.Label(self.screen_b, text="ユーザー検索画面").pack(pady=(0, 8))
        entry = ttk.Entry(self.screen_b, textvariable=self.text_search)
        entry.pack(fill='x')
        entry.bind("<Return>", lambda e: self.on_search())

        ttk.Button(self.screen_b, text="検索", command=self.on_search).pack(pady=5)
        ttk.Button(self.screen_b, text="一覧表示", command=self.on_list_all).pack(pady=2)

        nav = ttk.Frame(self.screen_b)
        nav.pack(pady=8)
        ttk.Button(nav, text="登録へ", command=self.show_screen_a).pack(side='left', padx=5)
        ttk.Button(nav, text="ログインへ", command=self.show_screen_c).pack(side='left', padx=5)

        self.output_text = Text(self.screen_b, height=14)
        self.output_text.pack(fill='both', expand=True, pady=(6, 0))

    # 追加：ログイン画面
    def build_screen_c(self):
        self.screen_c = ttk.Frame(self.root, padding=10)

        ttk.Label(self.screen_c, text="ログイン").pack(pady=(0, 8), anchor="w")

        ttk.Label(self.screen_c, text="アカウント名").pack(anchor='w')
        ent_user = ttk.Entry(self.screen_c, textvariable=self.login_username)
        ent_user.pack(fill='x')

        ttk.Label(self.screen_c, text="パスワード").pack(anchor='w', pady=(8, 0))
        ent_pw = ttk.Entry(self.screen_c, textvariable=self.login_password, show='*')
        ent_pw.pack(fill='x')
        ent_pw.bind("<Return>", lambda e: self.on_login())  # Enter でログイン

        btns = ttk.Frame(self.screen_c)
        btns.pack(pady=12)
        ttk.Button(btns, text="ログイン", command=self.on_login).pack(side='left', padx=5)
        ttk.Button(btns, text="登録画面へ", command=self.show_screen_a).pack(side='left', padx=5)
        ttk.Button(btns, text="検索画面へ", command=self.show_screen_b).pack(side='left', padx=5)

        # ログイン後の情報表示欄（簡易）
        self.login_info = Text(self.screen_c, height=10)
        self.login_info.pack(fill='both', expand=True, pady=(6, 0))

    def show_screen_a(self):
        for f in (getattr(self, "screen_b", None), getattr(self, "screen_c", None)):
            if f: f.pack_forget()
        self.screen_a.pack(fill='both', expand=True)

    def show_screen_b(self):
        for f in (getattr(self, "screen_a", None), getattr(self, "screen_c", None)):
            if f: f.pack_forget()
        self.screen_b.pack(fill='both', expand=True)
        self.output_text.delete('1.0', END)

    def show_screen_c(self):
        for f in (getattr(self, "screen_a", None), getattr(self, "screen_b", None)):
            if f: f.pack_forget()
        self.screen_c.pack(fill='both', expand=True)
        self.login_info.delete('1.0', END)
        # 状態ラベル更新（ログイン済みなら情報を表示）
        self.refresh_status()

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

    def on_search(self):
        disp = self.text_search.get().strip()
        result = self.logic.search(disp)
        self.output_text.delete('1.0', END)
        self.output_text.insert(END, result)

    def on_list_all(self):
        result = self.logic.list_all()
        self.output_text.delete('1.0', END)
        self.output_text.insert(END, result)

    # --- ここから追加：ログイン/ログアウトと状態更新 ---

    def on_login(self):
        username = self.login_username.get().strip()
        pw = self.login_password.get().strip()
        message, ok = self.logic.authenticate(username, pw)
        if ok:
            messagebox.showinfo("成功", message)
            self.login_password.set("")  # セキュリティ上、入力値はクリア
            self.refresh_status()
            # 簡易プロフィール表示
            info = self.logic.current_user() or {}
            self.login_info.delete('1.0', END)
            self.login_info.insert(END, f"ログイン中ユーザー\n")
            self.login_info.insert(END, f"  ユーザー名: {info.get('username','')}\n")
            self.login_info.insert(END, f"  表示名    : {info.get('display_name','')}\n")
            self.login_info.insert(END, f"  メール    : {info.get('email','')}\n")
        else:
            messagebox.showwarning("エラー", message)

    def on_logout(self):
        self.logic.logout()
        self.refresh_status()
        self.login_info.delete('1.0', END)
        messagebox.showinfo("情報", "ログアウトしました。")

    def refresh_status(self):
        """ヘッダのログイン状態表示とボタン活性/非活性の更新"""
        if self.logic.is_authenticated():
            info = self.logic.current_user()
            self.label_status.config(text=f"{info.get('display_name','')} さんでログイン中")
            self.btn_logout.state(["!disabled"])
        else:
            self.label_status.config(text="未ログイン")
            self.btn_logout.state(["disabled"])
