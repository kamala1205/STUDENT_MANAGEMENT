from tkinter import *
from tkinter import ttk, messagebox
from PIL import Image, ImageTk
import sqlite3


class ResultClass:
    def __init__(self, root):
        self.root = root
        self.root.title("Student Result Management System")
        self.root.geometry("1100x500+150+100")
        self.root.config(bg="white")

        # ================= DB =================
        self.conn = sqlite3.connect("rms.db")
        self.cur = self.conn.cursor()
        self.cur.execute("""
        CREATE TABLE IF NOT EXISTS result(
            roll TEXT PRIMARY KEY,
            name TEXT,
            course TEXT,
            marks TEXT,
            full_marks TEXT,
            percentage TEXT
        )
        """)
        self.conn.commit()

        # ================= VARIABLES =================
        self.var_roll = StringVar()
        self.var_name = StringVar()
        self.var_course = StringVar()
        self.var_marks = StringVar()
        self.var_full_marks = StringVar()

        # ================= TITLE =================
        Label(
            self.root,
            text="Add Student Results",
            font=("goudy old style", 20, "bold"),
            bg="#ffa500",
            fg="black"
        ).place(x=0, y=0, relwidth=1, height=50)

        # ================= LEFT FRAME =================
        left_frame = Frame(self.root, bg="white")
        left_frame.place(x=20, y=70, width=550, height=400)

        # Select Student
        Label(left_frame, text="Select Student", font=("times new roman", 15), bg="white").place(x=10, y=20)
        self.cmb_roll = ttk.Combobox(
            left_frame, textvariable=self.var_roll,
            font=("times new roman", 14), state="readonly"
        )
        self.cmb_roll.place(x=180, y=20, width=180)

        Button(
            left_frame, text="Search",
            font=("times new roman", 14),
            bg="#2196f3", fg="white",
            command=self.fetch_student
        ).place(x=380, y=18, width=90, height=30)

        # Name
        Label(left_frame, text="Name", font=("times new roman", 15), bg="white").place(x=10, y=80)
        Entry(
            left_frame, textvariable=self.var_name,
            font=("times new roman", 15), bg="#f0f0f0",
            state="readonly"
        ).place(x=180, y=80, width=290)

        # Course
        Label(left_frame, text="Course", font=("times new roman", 15), bg="white").place(x=10, y=140)
        Entry(
            left_frame, textvariable=self.var_course,
            font=("times new roman", 15), bg="#f0f0f0",
            state="readonly"
        ).place(x=180, y=140, width=290)

        # Marks Obtained
        Label(left_frame, text="Marks Obtained", font=("times new roman", 15), bg="white").place(x=10, y=200)
        Entry(
            left_frame, textvariable=self.var_marks,
            font=("times new roman", 15), bg="lightyellow"
        ).place(x=180, y=200, width=180)

        # Full Marks
        Label(left_frame, text="Full Marks", font=("times new roman", 15), bg="white").place(x=10, y=260)
        Entry(
            left_frame, textvariable=self.var_full_marks,
            font=("times new roman", 15), bg="lightyellow"
        ).place(x=180, y=260, width=180)

        # Buttons
        Button(
            left_frame, text="Submit",
            font=("times new roman", 15),
            bg="#4caf50", fg="white",
            command=self.submit
        ).place(x=180, y=320, width=120, height=40)

        Button(
            left_frame, text="Clear",
            font=("times new roman", 15),
            bg="#9e9e9e", fg="black",
            command=self.clear
        ).place(x=320, y=320, width=120, height=40)

        # ================= RIGHT IMAGE =================
        try:
            img = Image.open("images/result.jpg")  # <-- YOUR IMAGE
            img = img.resize((420, 300), Image.LANCZOS)
            self.result_img = ImageTk.PhotoImage(img)
            Label(self.root, image=self.result_img, bg="white").place(x=620, y=100)
        except:
            pass

        self.load_students()

    # ================= FUNCTIONS =================
    def load_students(self):
        self.cur.execute("SELECT roll FROM student")
        rolls = [row[0] for row in self.cur.fetchall()]
        self.cmb_roll["values"] = rolls

    def fetch_student(self):
        if self.var_roll.get() == "":
            messagebox.showerror("Error", "Select Roll No")
            return
        self.cur.execute("SELECT name, course FROM student WHERE roll=?", (self.var_roll.get(),))
        row = self.cur.fetchone()
        if row:
            self.var_name.set(row[0])
            self.var_course.set(row[1])
        else:
            messagebox.showerror("Error", "Student not found")

    def submit(self):
        if self.var_marks.get() == "" or self.var_full_marks.get() == "":
            messagebox.showerror("Error", "Enter marks")
            return

        try:
            per = (int(self.var_marks.get()) / int(self.var_full_marks.get())) * 100
        except:
            messagebox.showerror("Error", "Invalid marks")
            return

        self.cur.execute(
            "INSERT OR REPLACE INTO result VALUES (?,?,?,?,?,?)",
            (
                self.var_roll.get(),
                self.var_name.get(),
                self.var_course.get(),
                self.var_marks.get(),
                self.var_full_marks.get(),
                f"{per:.2f}"
            )
        )
        self.conn.commit()
        messagebox.showinfo("Success", "Result Added Successfully")

    def clear(self):
        self.var_roll.set("")
        self.var_name.set("")
        self.var_course.set("")
        self.var_marks.set("")
        self.var_full_marks.set("")


if __name__ == "__main__":
    root = Tk()
    ResultClass(root)
    root.mainloop()
