from tkinter import *
from tkinter import ttk, messagebox
import sqlite3


class StudentClass:
    def __init__(self, root):
        self.root = root
        self.root.title("Result Management System")
        self.root.geometry("1200x720+150+50")
        self.root.config(bg="white")

        # ================= DB =================
        self.conn = sqlite3.connect("rms.db")
        self.cur = self.conn.cursor()
        self.cur.execute("""
        CREATE TABLE IF NOT EXISTS student(
            roll TEXT PRIMARY KEY,
            name TEXT,
            email TEXT,
            gender TEXT,
            dob TEXT,
            contact TEXT,
            course TEXT,
            admission TEXT,
            state TEXT,
            city TEXT,
            pin TEXT,
            address TEXT
        )
        """)
        self.conn.commit()

        # ================= TITLE =================
        Label(
            self.root, text="Manage Student Details",
            font=("goudy old style", 22, "bold"),
            bg="#0b5377", fg="white"
        ).place(x=0, y=0, relwidth=1, height=50)

        # ================= VARIABLES =================
        self.var_roll = StringVar()
        self.var_name = StringVar()
        self.var_email = StringVar()
        self.var_gender = StringVar()
        self.var_dob = StringVar()
        self.var_contact = StringVar()
        self.var_course = StringVar()
        self.var_admission = StringVar()
        self.var_state = StringVar()
        self.var_city = StringVar()
        self.var_pin = StringVar()
        self.var_search = StringVar()   # ✅ SEARCH VAR

        # ================= FORM =================
        y = 70
        gap = 45

        def lbl(t, x, y): Label(self.root, text=t, bg="white", font=("times new roman", 15)).place(x=x, y=y)
        def ent(v, x, y): Entry(self.root, textvariable=v, bg="lightyellow", font=("times new roman", 15)).place(x=x, y=y, width=180)

        lbl("Roll No.", 20, y); ent(self.var_roll, 130, y)
        lbl("D.O.B", 340, y); ent(self.var_dob, 560, y)

        y += gap
        lbl("Name", 20, y); ent(self.var_name, 130, y)
        lbl("Contact", 340, y); ent(self.var_contact, 560, y)

        y += gap
        lbl("Email", 20, y); ent(self.var_email, 130, y)
        lbl("Course", 340, y)
        ttk.Combobox(self.root, textvariable=self.var_course,
                     values=("Select", "Python", "Java", "C++"),
                     state="readonly").place(x=560, y=y, width=180)

        y += gap
        lbl("Gender", 20, y)
        ttk.Combobox(self.root, textvariable=self.var_gender,
                     values=("Male", "Female", "Other"),
                     state="readonly").place(x=130, y=y, width=180)
        lbl("Admission", 340, y); ent(self.var_admission, 560, y)

        y += gap
        lbl("State", 20, y); ent(self.var_state, 130, y)
        lbl("City", 340, y); ent(self.var_city, 560, y)

        y += gap
        lbl("Pin", 20, y); ent(self.var_pin, 130, y)

        y += gap
        lbl("Address", 20, y)
        self.txt_address = Text(self.root, bg="lightyellow", font=("times new roman", 15))
        self.txt_address.place(x=130, y=y, width=610, height=90)

        # ================= BUTTONS =================
        Button(self.root, text="Save", bg="#2196f3", fg="white",
               font=("times new roman", 15), command=self.save).place(x=130, y=560, width=120, height=40)

        Button(self.root, text="Update", bg="#4caf50", fg="white",
               font=("times new roman", 15), command=self.update).place(x=270, y=560, width=120, height=40)

        Button(self.root, text="Delete", bg="#f44336", fg="white",
               font=("times new roman", 15), command=self.delete).place(x=410, y=560, width=120, height=40)

        Button(self.root, text="Clear", bg="#607d8b", fg="white",
               font=("times new roman", 15), command=self.clear).place(x=550, y=560, width=120, height=40)

        # ================= SEARCH BAR =================
        Label(self.root, text="Search | Roll No", bg="white",
              font=("times new roman", 15)).place(x=760, y=40)

        Entry(self.root, textvariable=self.var_search, bg="lightyellow",
              font=("times new roman", 15)).place(x=930, y=40, width=150)

        Button(self.root, text="Search", bg="#2196f3", fg="white",
               font=("times new roman", 14), command=self.search).place(x=1090, y=38, width=90, height=30)

        Button(self.root, text="Show All", bg="#4caf50", fg="white",
               font=("times new roman", 14), command=self.show).place(x=1090, y=75, width=90, height=30)

        # ================= TABLE =================
        frame = Frame(self.root, bd=2, relief=RIDGE)
        frame.place(x=760, y=110, width=420, height=510)

        scroll_y = Scrollbar(frame, orient=VERTICAL)
        scroll_x = Scrollbar(frame, orient=HORIZONTAL)

        self.table = ttk.Treeview(
            frame,
            columns=("roll","name","email","gender","dob","contact","course",
                     "admission","state","city","pin","address"),
            yscrollcommand=scroll_y.set,
            xscrollcommand=scroll_x.set
        )

        scroll_y.pack(side=RIGHT, fill=Y)
        scroll_x.pack(side=BOTTOM, fill=X)
        self.table.pack(fill=BOTH, expand=1)

        scroll_y.config(command=self.table.yview)
        scroll_x.config(command=self.table.xview)

        for col in self.table["columns"]:
            self.table.heading(col, text=col.capitalize())
            self.table.column(col, width=120)

        self.table["show"] = "headings"
        self.table.bind("<ButtonRelease-1>", self.get_data)

        self.show()

    # ================= FUNCTIONS =================
    def get_data(self, ev):
        row = self.table.focus()
        data = self.table.item(row)["values"]
        if data:
            self.var_roll.set(data[0])
            self.var_name.set(data[1])
            self.var_email.set(data[2])
            self.var_gender.set(data[3])
            self.var_dob.set(data[4])
            self.var_contact.set(data[5])
            self.var_course.set(data[6])
            self.var_admission.set(data[7])
            self.var_state.set(data[8])
            self.var_city.set(data[9])
            self.var_pin.set(data[10])
            self.txt_address.delete("1.0", END)
            self.txt_address.insert(END, data[11])

    def save(self):
        if self.var_roll.get() == "":
            messagebox.showerror("Error", "Roll No required")
            return
        self.cur.execute(
            "INSERT OR REPLACE INTO student VALUES (?,?,?,?,?,?,?,?,?,?,?,?)",
            (
                self.var_roll.get(), self.var_name.get(), self.var_email.get(),
                self.var_gender.get(), self.var_dob.get(), self.var_contact.get(),
                self.var_course.get(), self.var_admission.get(),
                self.var_state.get(), self.var_city.get(),
                self.var_pin.get(), self.txt_address.get("1.0", END)
            )
        )
        self.conn.commit()
        self.show()
        messagebox.showinfo("Success", "Student Saved Successfully")

    def update(self):
        self.save()

    def delete(self):
        if self.var_roll.get() == "":
            messagebox.showerror("Error", "Select a student first")
            return
        self.cur.execute("DELETE FROM student WHERE roll=?", (self.var_roll.get(),))
        self.conn.commit()
        self.show()
        self.clear()
        messagebox.showinfo("Deleted", "Student Deleted Successfully")

    def clear(self):
        for v in [self.var_roll,self.var_name,self.var_email,self.var_gender,self.var_dob,
                  self.var_contact,self.var_course,self.var_admission,
                  self.var_state,self.var_city,self.var_pin]:
            v.set("")
        self.txt_address.delete("1.0", END)

    def show(self):
        self.table.delete(*self.table.get_children())
        for row in self.cur.execute("SELECT * FROM student"):
            self.table.insert("", END, values=row)

    def search(self):
        if self.var_search.get() == "":
            messagebox.showerror("Error", "Enter Roll No to search")
            return
        self.table.delete(*self.table.get_children())
        for row in self.cur.execute("SELECT * FROM student WHERE roll=?", (self.var_search.get(),)):
            self.table.insert("", END, values=row)


if __name__ == "__main__":
    root = Tk()
    StudentClass(root)
    root.mainloop()
