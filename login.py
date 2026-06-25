from tkinter import *
from tkinter import ttk, messagebox
from PIL import Image, ImageTk
import sqlite3
import time, math
from dashboard import RMS


class Login:
    def __init__(self, root):
        self.root = root
        self.root.title("Login System")
        self.root.state("zoomed")
        self.root.config(bg="#021e2f")

        # ================= DB =================
        self.conn = sqlite3.connect("rms.db")
        self.cur = self.conn.cursor()

        # ================= BACKGROUND =================
        Frame(self.root, bg="#0492c2").place(x=0, y=0, relwidth=0.5, relheight=1)
        Frame(self.root, bg="#021e2f").place(relx=0.5, y=0, relwidth=0.5, relheight=1)

        # ================= MAIN FRAME =================
        main = Frame(self.root, bg="white")
        main.place(relx=0.5, rely=0.5, anchor=CENTER, width=900, height=450)

        # ================= CLOCK CANVAS =================
        self.clock_canvas = Canvas(main, width=350, height=450,
                                   bg="#021e2f", highlightthickness=0)
        self.clock_canvas.place(x=0, y=0)

        img = Image.open("images/c.png").resize((350, 450), Image.LANCZOS)
        self.clock_bg = ImageTk.PhotoImage(img)
        self.clock_canvas.create_image(175, 225, image=self.clock_bg)

        self.clock_canvas.create_text(
            175, 40, text="WebCode Clock",
            fill="white", font=("times new roman", 22, "bold")
        )

        self.cx, self.cy = 175, 225
        self.radius = 120
        self.update_clock()

        # ================= LOGIN FORM =================
        right = Frame(main, bg="white")
        right.place(x=350, y=0, width=550, height=450)

        Label(right, text="LOGIN HERE",
              font=("goudy old style", 25, "bold"),
              fg="#0492c2", bg="white").place(x=170, y=40)

        self.var_email = StringVar()
        self.var_pass = StringVar()

        Label(right, text="EMAIL ADDRESS",
              font=("times new roman", 14),
              bg="white").place(x=80, y=120)

        Entry(right, textvariable=self.var_email,
              font=("times new roman", 14),
              bg="#e6e6e6").place(x=80, y=150, width=380)

        Label(right, text="PASSWORD",
              font=("times new roman", 14),
              bg="white").place(x=80, y=200)

        Entry(right, textvariable=self.var_pass,
              show="*", font=("times new roman", 14),
              bg="#e6e6e6").place(x=80, y=230, width=380)

        Button(right, text="Login",
               font=("times new roman", 15, "bold"),
               bg="#c2185b", fg="white",
               cursor="hand2",
               command=self.login).place(x=200, y=290, width=150, height=40)

        Button(right, text="Register new Account?",
               font=("times new roman", 12),
               bg="white", fg="red", bd=0,
               cursor="hand2",
               command=self.open_register).place(x=80, y=350)

        Button(right, text="Forget Password?",
               font=("times new roman", 12),
               bg="white", fg="red", bd=0,
               cursor="hand2",
               command=self.forget_password).place(x=320, y=350)

    # ================= CLOCK =================
    def update_clock(self):
        self.clock_canvas.delete("hands")
        t = time.localtime()

        sec_ang = math.radians(t.tm_sec * 6 - 90)
        min_ang = math.radians(t.tm_min * 6 - 90)
        hr_ang = math.radians((t.tm_hour % 12) * 30 + t.tm_min * 0.5 - 90)

        self.draw_hand(sec_ang, self.radius, "red", 1)
        self.draw_hand(min_ang, self.radius - 20, "white", 3)
        self.draw_hand(hr_ang, self.radius - 40, "white", 5)

        self.root.after(1000, self.update_clock)

    def draw_hand(self, angle, length, color, width):
        x = self.cx + length * math.cos(angle)
        y = self.cy + length * math.sin(angle)
        self.clock_canvas.create_line(
            self.cx, self.cy, x, y,
            fill=color, width=width, tags="hands"
        )

    # ================= LOGIN =================
    def login(self):
        if self.var_email.get() == "" or self.var_pass.get() == "":
            messagebox.showerror("Error", "All fields required")
            return

        self.cur.execute(
            "SELECT * FROM users WHERE email=? AND password=?",
            (self.var_email.get(), self.var_pass.get())
        )
        row = self.cur.fetchone()

        if row is None:
            messagebox.showerror("Error", "Invalid Email or Password")
        else:
            messagebox.showinfo("Success", "Login Successful")
            self.root.destroy()
            root = Tk()
            RMS(root)
            root.mainloop()

    # ================= REGISTER =================
    def open_register(self):
        self.root.destroy()
        from register import Register   # ✅ SAFE LOCAL IMPORT
        root = Tk()
        Register(root)
        root.mainloop()

    # ================= FORGET PASSWORD =================
    def forget_password(self):
        messagebox.showinfo("Info", "Feature already implemented in your code")


if __name__ == "__main__":
    root = Tk()
    Login(root)
    root.mainloop()
