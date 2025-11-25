from tkinter import messagebox
from tkinter import *
import json
import os

DATA_FILE = "gradebook.json"

def save_data():
    with open(DATA_FILE, "w", encoding="utf-8") as f:
        json.dump(courses, f, indent=4)

def load_data():
    global courses
    if os.path.exists(DATA_FILE):
        with open(DATA_FILE, "r", encoding="utf-8") as f:
            courses = json.load(f)
    else:
        courses = {}

load_data()

def add_course_window():
    win = Toplevel(root)
    win.title("Add Course")

    Label(win, text="Course Code").grid(row=0, column=0)
    Label(win, text="Course Name").grid(row=1, column=0)
    Label(win, text="Credits").grid(row=2, column=0)
    Label(win, text="Semester").grid(row=3, column=0)
    Label(win, text="Score").grid(row=4, column=0)

    code = Entry(win)
    name = Entry(win)
    credits = Entry(win)
    semester = Entry(win)
    score = Entry(win)

    code.grid(row=0, column=1)
    name.grid(row=1, column=1)
    credits.grid(row=2, column=1)
    semester.grid(row=3, column=1)
    score.grid(row=4, column=1)

    def submit():
        c = code.get()
        if c in courses:
            messagebox.showerror("Error", "Course already exists.")
            return
        courses[c] = {
            "name": name.get(),
            "credits": int(credits.get()),
            "semester": int(semester.get()),
            "score": float(score.get())
        }
        save_data()
        messagebox.showinfo("Success", "Course added!")
        win.destroy()

    Button(win, text="Add Course", command=submit).grid(row=5, column=0, columnspan=2)


def update_course_window():
    win = Toplevel(root)
    win.title("Update Course")

    Label(win, text="Enter Course Code").grid(row=0, column=0)
    code_entry = Entry(win)
    code_entry.grid(row=0, column=1)

    def load_course():
        code = code_entry.get()
        if code not in courses:
            messagebox.showerror("Error", "Course not found.")
            return

        info = courses[code]

        labels = ["name", "credits", "semester", "score"]
        entries = {}

        for i, field in enumerate(labels, start=1):
            Label(win, text=field.capitalize()).grid(row=i, column=0)
            e = Entry(win)
            e.insert(0, info[field])
            e.grid(row=i, column=1)
            entries[field] = e

        def save_updates():
            for field, e in entries.items():
                val = e.get()
                if field in ["credits", "semester"]:
                    val = int(val)
                elif field == "score":
                    val = float(val)
                courses[code][field] = val

            save_data()
            messagebox.showinfo("Success", "Course updated!")
            win.destroy()

        Button(win, text="Save Changes", command=save_updates).grid(row=5, column=0, columnspan=2)

    Button(win, text="Load Course", command=load_course).grid(row=1, column=0, columnspan=2)

def delete_course_window():
    win = Toplevel(root)
    win.title("Delete Course")

    Label(win, text="Enter Course Code").grid(row=0, column=0)
    code_entry = Entry(win)
    code_entry.grid(row=0, column=1)

    def delete():
        code = code_entry.get()
        if code not in courses:
            messagebox.showerror("Error", "Course not found.")
            return
        courses.pop(code)
        save_data()
        messagebox.showinfo("Success", "Course deleted!")
        win.destroy()

    Button(win, text="Delete", command=delete).grid(row=1, column=0, columnspan=2)

def view_courses_window():
    win = Toplevel(root)
    win.title("View Gradebook")
    win.geometry("520x500")

    # Create a label
    my_label = Label(win, text="Search for a course here...", font=("Helvetica", 13), fg="grey")
    my_label.pack(pady=10)
    # Create an entry box
    my_entry = Entry(win, font=("Helvetica", 15))
    my_entry.pack(pady=10)

    ## update + check
    text = Text(win, width=120, height=40)
    text.pack()

    def update(data):
        # Clear all text 
        text.delete("1.0", END)
        # Type out all data
        text.insert(END, f"----- Courses details -----\n")
        text.insert(END, f"{'Code':<8} {'Name':<35} {'Credits':<10} {'Semester':<10} {'Score':<10}\n")
        text.insert(END, f"{'-' * 73}\n" )
        for code, info in data.items():
            text.insert(END, f"{code:<8} {info['name']:<35} {info['credits']:<10} {info['semester']:<10} {info['score']:<10}\n")

    def check(e): # Constant check and filter
        typed = my_entry.get()

        if typed == '':
            data = courses
        else: 
            data = {}
            for code, info in courses.items():
                if typed.lower() in info['name'].lower():
                    data.update({code: info})
                elif typed.lower() in code.lower():
                    data.update({code: info})

        update(data)

    update(courses)

    my_entry.bind("<KeyRelease>", check)



def gpa_window():
    win = Toplevel(root)
    win.title("Calculate GPA")

    Label(win, text="Semester: ").grid(row=0, column=0)
    sem_entry = Entry(win)
    sem_entry.grid(row=0, column=1)

    def calc():
        semester = int(sem_entry.get())
        sem_courses = [c for c in courses.values() if c["semester"] == semester]

        if not sem_courses:
            messagebox.showinfo("Result", "No courses found for that semester.")
            return

        total_points = sum(c["score"] * c["credits"] for c in sem_courses)
        total_credits = sum(c["credits"] for c in sem_courses)
        gpa = total_points / total_credits

        messagebox.showinfo("GPA Result", f"GPA for Semester {semester}: {gpa:.2f}")

    Button(win, text="Calculate", command=calc).grid(row=1, column=0, columnspan=2)

# MAIN WINDOW
root = Tk()
root.title("Student Gradebook")
root.geometry("400x300")

Button(root, text="Add Course", width=20, command=add_course_window).pack(pady=10)
Button(root, text="Update Course", width=20, command=update_course_window).pack(pady=10)
Button(root, text="Delete Course", width=20, command=delete_course_window).pack(pady=10)
Button(root, text="View Gradebook", width=20, command=view_courses_window).pack(pady=10)
Button(root, text="Calculate GPA", width=20, command=gpa_window).pack(pady=10)
Button(root, text="Exit", width=20, command=root.destroy).pack(pady=20)

root.mainloop()
