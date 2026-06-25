from tkinter import *
from PIL import Image, ImageTk
from course import CourseClass
from student import StudentClass
from result import ResultClass
from view_result import ViewResultClass


class RMS:
    def __init__(self, root):
        self.root = root
        self.root.title("Student Result Management System")
        self.root.geometry("1350x700+0+0")
        self.root.config(bg="white")

        # ===== LOGO =====
        self.logo_dash = ImageTk.PhotoImage(file="Images/logo_p.png")

        # ===== TITLE =====
        Label(
            self.root,
            text="Student Result Management System",
            image=self.logo_dash,
            compound=LEFT,
            padx=10,
            font=("goudy old style", 20, "bold"),
            bg="#033054",
            fg="white"
        ).place(x=0, y=0, relwidth=1, height=50)

        # ===== MENU =====
        M_Frame = LabelFrame(
            self.root, text="Menus",
            font=("times new roman", 15), bg="white"
        )
        M_Frame.place(x=10, y=70, width=1510, height=80)

        Button(M_Frame, text="Course",
               font=("gudy old style", 15, "bold"),
               bg="#0b5377", fg="white",
               command=self.add_course).place(x=40, y=5, width=200, height=40)

        Button(M_Frame, text="Student",
               font=("gudy old style", 15, "bold"),
               bg="#0b5377", fg="white",
               command=self.add_student).place(x=280, y=5, width=200, height=40)

        Button(M_Frame, text="Result",
               font=("gudy old style", 15, "bold"),
               bg="#0b5377", fg="white",
               command=self.add_result).place(x=520, y=5, width=200, height=40)

        Button(M_Frame, text="View Students Results",
               font=("gudy old style", 15, "bold"),
               bg="#0b5377", fg="white",
               command=self.view_result).place(x=760, y=5, width=220, height=40)

        Button(M_Frame, text="Logout",
               font=("gudy old style", 15, "bold"),
               bg="#0b5377", fg="white",
               command=self.logout).place(x=1020, y=5, width=200, height=40)

        Button(M_Frame, text="Exit",
               font=("gudy old style", 15, "bold"),
               bg="#0b5377", fg="white",
               command=self.root.destroy).place(x=1250, y=5, width=200, height=40)

        # ===== BACKGROUND IMAGE =====
        self.bg_img = Image.open("images/bg.png")
        self.bg_img = self.bg_img.resize((1050, 400), Image.LANCZOS)
        self.bg_img = ImageTk.PhotoImage(self.bg_img)

        Label(self.root, image=self.bg_img).place(
            x=400, y=180, width=1050, height=400
        )

        # ===== COUNTERS =====
        Label(self.root, text="Total Courses\n[ 0 ]",
              font=("gudy old style", 20),
              bd=10, relief=RIDGE,
              bg="#e43b06", fg="white"
              ).place(x=400, y=580, width=300, height=100)

        Label(self.root, text="Total Students\n[ 0 ]",
              font=("gudy old style", 20),
              bd=10, relief=RIDGE,
              bg="#0676ad", fg="white"
              ).place(x=780, y=580, width=300, height=100)

        Label(self.root, text="Total Results\n[ 0 ]",
              font=("gudy old style", 20),
              bd=10, relief=RIDGE,
              bg="#038074", fg="white"
              ).place(x=1147, y=580, width=300, height=100)

        # ===== FOOTER =====
        Label(
            self.root,
            text="SRMS - Student Result Management System\nContact us for any Technical Issue: 9900887766",
            font=("goudy old style", 18, "bold"),
            bg="#262626",
            fg="white"
        ).pack(side=BOTTOM, fill=X)

    # ===== FUNCTIONS =====
    def add_course(self):
        CourseClass(Toplevel(self.root))

    def add_student(self):
        StudentClass(Toplevel(self.root))

    def add_result(self):
        ResultClass(Toplevel(self.root))

    def view_result(self):
        ViewResultClass(Toplevel(self.root))

    def logout(self):
        self.root.destroy()
        from login import Login
        root = Tk()
        Login(root)
        root.mainloop()


if __name__ == "__main__":
    root = Tk()
    RMS(root)
    root.mainloop()
