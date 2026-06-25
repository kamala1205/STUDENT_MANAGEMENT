from tkinter import *
from tkinter import ttk, messagebox
from PIL import Image, ImageTk
import sqlite3


class Register:
    def __init__(self, root):
        self.root = root
        self.root.title("Registration Window")
        self.root.state("zoomed")
        self.root.config(bg="white")

        # ========== DB ==========
        self.conn = sqlite3.connect("rms.db")
        self.cur = self.conn.cursor()
        self.cur.execute("""
        CREATE TABLE IF NOT EXISTS users(
            fname TEXT,
            lname TEXT,
            contact TEXT,
            email TEXT PRIMARY KEY,
            question TEXT,
            answer TEXT,
            password TEXT
        )
        """)
        self.conn.commit()

        # ========== SCREEN SIZE ==========
        sw = self.root.winfo_screenwidth()
        sh = self.root.winfo_screenheight()

        # ========== BACKGROUND ==========
        bg = Image.open("images/b2.jpg").resize((sw, sh), Image.LANCZOS)
        self.bg_img = ImageTk.PhotoImage(bg)
        Label(self.root, image=self.bg_img).place(x=0, y=0, relwidth=1, relheight=1)

        # ========== MAIN FRAME ==========
        main = Frame(self.root, bg="white")
        main.place(x=(sw-900)//2, y=(sh-500)//2, width=900, height=500)

        # ========== LEFT IMAGE ==========
        side = Image.open("images/side.png").resize((350, 500), Image.LANCZOS)
        self.side_img = ImageTk.PhotoImage(side)
        Label(main, image=self.side_img).place(x=0, y=0, width=350, height=500)

        # ===== SIGN IN BUTTON =====
        Button(
            main, text="Sign In",
            font=("times new roman", 12, "bold"),
            bg="white", cursor="hand2",
            command=self.open_login
        ).place(x=110, y=380, width=120)

        # ========== RIGHT FORM ==========
        right = Frame(main, bg="white")
        right.place(x=370, y=0, width=520, height=500)

        Label(
            right, text="REGISTER HERE",
            font=("goudy old style", 22, "bold"),
            fg="green", bg="white"
        ).place(x=130, y=20)

        # VARIABLES
        self.var_fname = StringVar()
        self.var_lname = StringVar()
        self.var_contact = StringVar()
        self.var_email = StringVar()
        self.var_question = StringVar()
        self.var_answer = StringVar()
        self.var_pass = StringVar()
        self.var_cpass = StringVar()
        self.var_chk = IntVar()

        # ROW 1
        Label(right, text="First Name", bg="white").place(x=30, y=90)
        Entry(right, textvariable=self.var_fname, bg="#f0f0f0").place(x=30, y=115, width=200)

        Label(right, text="Last Name", bg="white").place(x=270, y=90)
        Entry(right, textvariable=self.var_lname, bg="#f0f0f0").place(x=270, y=115, width=200)

        # ROW 2
        Label(right, text="Contact No.", bg="white").place(x=30, y=155)
        Entry(right, textvariable=self.var_contact, bg="#f0f0f0").place(x=30, y=180, width=200)

        Label(right, text="Email", bg="white").place(x=270, y=155)
        Entry(right, textvariable=self.var_email, bg="#f0f0f0").place(x=270, y=180, width=200)

        # ROW 3
        Label(right, text="Security Question", bg="white").place(x=30, y=220)
        cmb = ttk.Combobox(
            right, textvariable=self.var_question,
            values=("Select", "Birth Place", "Pet Name", "Best Friend"),
            state="readonly"
        )
        cmb.place(x=30, y=245, width=200)
        cmb.current(0)

        Label(right, text="Answer", bg="white").place(x=270, y=220)
        Entry(right, textvariable=self.var_answer, bg="#f0f0f0").place(x=270, y=245, width=200)

        # ROW 4
        Label(right, text="Password", bg="white").place(x=30, y=285)
        Entry(right, textvariable=self.var_pass, show="*", bg="#f0f0f0").place(x=30, y=310, width=200)

        Label(right, text="Confirm Password", bg="white").place(x=270, y=285)
        Entry(right, textvariable=self.var_cpass, show="*", bg="#f0f0f0").place(x=270, y=310, width=200)

        # TERMS
        Checkbutton(
            right, text="I Agree Terms & Conditions",
            variable=self.var_chk, bg="white"
        ).place(x=30, y=350)

        Button(
            right, text="REGISTER NOW →",
            bg="#4caf50", fg="white",
            font=("times new roman", 14, "bold"),
            command=self.register
        ).place(x=160, y=390, width=220, height=40)

    # ========== REGISTER FUNCTION ==========
    def register(self):
        if self.var_fname.get() == "" or self.var_email.get() == "":
            messagebox.showerror("Error", "All fields required")
            return
        if self.var_pass.get() != self.var_cpass.get():
            messagebox.showerror("Error", "Passwords do not match")
            return
        if self.var_chk.get() == 0:
            messagebox.showerror("Error", "Agree to terms")
            return

        try:
            self.cur.execute(
                "INSERT INTO users VALUES (?,?,?,?,?,?,?)",
                (
                    self.var_fname.get(),
                    self.var_lname.get(),
                    self.var_contact.get(),
                    self.var_email.get(),
                    self.var_question.get(),
                    self.var_answer.get(),
                    self.var_pass.get()
                )
            )
            self.conn.commit()
            messagebox.showinfo("Success", "Registered Successfully")
            self.open_login()

        except sqlite3.IntegrityError:
            messagebox.showerror("Error", "Email already registered")

    # ========== OPEN LOGIN (SAFE IMPORT) ==========
    def open_login(self):
        self.root.destroy()
        from login import Login   # ✅ LOCAL IMPORT (NO CIRCULAR ERROR)
        root = Tk()
        Login(root)
        root.mainloop()


if __name__ == "__main__":
    root = Tk()
    Register(root)
    root.mainloop()
