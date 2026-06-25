from tkinter import *
from tkinter import ttk, messagebox
import sqlite3


class ViewResultClass:
    def __init__(self, root):
        self.root = root
        self.root.title("Result Management System")
        self.root.geometry("1100x500+200+100")
        self.root.config(bg="white")

        # ================= VARIABLES =================
        self.var_search = StringVar()

        # ================= TITLE =================
        Label(
            self.root,
            text="View Student Results",
            font=("goudy old style", 22, "bold"),
            bg="#ffa500",
            fg="black"
        ).place(x=0, y=0, relwidth=1, height=50)

        # ================= SEARCH =================
        Label(
            self.root, text="Search By | Roll No.",
            font=("times new roman", 15),
            bg="white"
        ).place(x=200, y=80)

        Entry(
            self.root, textvariable=self.var_search,
            font=("times new roman", 15),
            bg="lightyellow"
        ).place(x=400, y=80, width=200)

        Button(
            self.root, text="Search",
            font=("times new roman", 15),
            bg="#2196f3", fg="white",
            command=self.search
        ).place(x=620, y=78, width=100, height=30)

        Button(
            self.root, text="Clear",
            font=("times new roman", 15),
            bg="#9e9e9e", fg="black",
            command=self.clear
        ).place(x=740, y=78, width=100, height=30)

        # ================= TABLE =================
        frame = Frame(self.root, bd=2, relief=RIDGE)
        frame.place(x=50, y=150, width=1000, height=200)

        scroll_x = Scrollbar(frame, orient=HORIZONTAL)
        scroll_y = Scrollbar(frame, orient=VERTICAL)

        self.table = ttk.Treeview(
            frame,
            columns=("roll", "name", "course", "marks", "total", "percentage"),
            xscrollcommand=scroll_x.set,
            yscrollcommand=scroll_y.set
        )

        scroll_x.pack(side=BOTTOM, fill=X)
        scroll_y.pack(side=RIGHT, fill=Y)
        scroll_x.config(command=self.table.xview)
        scroll_y.config(command=self.table.yview)

        self.table.pack(fill=BOTH, expand=1)

        self.table.heading("roll", text="Roll No")
        self.table.heading("name", text="Name")
        self.table.heading("course", text="Course")
        self.table.heading("marks", text="Marks Obtained")
        self.table.heading("total", text="Total Marks")
        self.table.heading("percentage", text="Percentage")

        self.table["show"] = "headings"

        # ================= DELETE =================
        Button(
            self.root, text="Delete",
            font=("times new roman", 15),
            bg="red", fg="white",
            command=self.delete
        ).place(x=500, y=380, width=120, height=40)

        self.show_all()

    # ================= DATABASE =================
    def connect(self):
        return sqlite3.connect("rms.db")

    def show_all(self):
        con = self.connect()
        cur = con.cursor()
        cur.execute("SELECT * FROM result")
        rows = cur.fetchall()
        self.table.delete(*self.table.get_children())
        for row in rows:
            self.table.insert("", END, values=row)
        con.close()

    def search(self):
        if self.var_search.get() == "":
            messagebox.showerror("Error", "Enter Roll No")
            return
        con = self.connect()
        cur = con.cursor()
        cur.execute("SELECT * FROM result WHERE roll=?", (self.var_search.get(),))
        row = cur.fetchone()
        self.table.delete(*self.table.get_children())
        if row:
            self.table.insert("", END, values=row)
        else:
            messagebox.showinfo("Info", "No record found")
        con.close()

    def clear(self):
        self.var_search.set("")
        self.show_all()

    def delete(self):
        selected = self.table.focus()
        if not selected:
            messagebox.showerror("Error", "Select a record")
            return
        data = self.table.item(selected)["values"]
        roll = data[0]

        con = self.connect()
        cur = con.cursor()
        cur.execute("DELETE FROM result WHERE roll=?", (roll,))
        con.commit()
        con.close()

        messagebox.showinfo("Success", "Result Deleted")
        self.show_all()


if __name__ == "__main__":
    root = Tk()
    ViewResultClass(root)
    root.mainloop()
