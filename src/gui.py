from openpyxl import Workbook
import tkinter as tk
from tkinter import ttk, messagebox
import sqlite3

from employee import (
    add_employee,
    view_employees,
    update_employee,
    delete_employee,
    search_employee
)

# ================= FUNCTIONS =================

def clear_entries():
    name_entry.delete(0, tk.END)
    age_entry.delete(0, tk.END)
    department_entry.delete(0, tk.END)
    salary_entry.delete(0, tk.END)


def load_data():

    for row in employee_table.get_children():
        employee_table.delete(row)

    employees = view_employees()

    if employees:
        for employee in employees:
            employee_table.insert("", tk.END, values=employee)


def add_data():

    name = name_entry.get().strip()
    age = age_entry.get().strip()
    department = department_entry.get().strip()
    salary = salary_entry.get().strip()

    if name == "" or age == "" or department == "" or salary == "":
        messagebox.showerror("Error", "All fields are required.")
        return

    try:
        age = int(age)
        salary = float(salary)
    except ValueError:
        messagebox.showerror("Error", "Age and Salary must be numeric.")
        return

    add_employee(name, age, department, salary)

    messagebox.showinfo("Success", "Employee Added Successfully!")

    clear_entries()
    load_data()


def select_record(event):

    selected = employee_table.focus()

    if not selected:
        return

    values = employee_table.item(selected, "values")

    if values:

        clear_entries()

        name_entry.insert(0, values[1])
        age_entry.insert(0, values[2])
        department_entry.insert(0, values[3])
        salary_entry.insert(0, values[4])


def update_data():

    selected = employee_table.focus()

    if not selected:
        messagebox.showerror("Error", "Select an employee first.")
        return

    values = employee_table.item(selected, "values")

    employee_id = values[0]

    try:

        update_employee(
            employee_id,
            name_entry.get(),
            int(age_entry.get()),
            department_entry.get(),
            float(salary_entry.get())
        )

        messagebox.showinfo(
            "Success",
            "Employee Updated Successfully!"
        )

        load_data()
        clear_entries()

    except ValueError:
        messagebox.showerror("Error", "Invalid Age or Salary.")


def delete_data():

    selected = employee_table.focus()

    if not selected:
        messagebox.showerror("Error", "Select an employee first.")
        return

    values = employee_table.item(selected, "values")

    employee_id = values[0]

    answer = messagebox.askyesno(
        "Delete",
        "Are you sure you want to delete this employee?"
    )

    if answer:

        delete_employee(employee_id)

        messagebox.showinfo(
            "Success",
            "Employee Deleted Successfully!"
        )

        load_data()
        clear_entries()

def search_data():

    keyword = search_entry.get().strip()

    if keyword == "":
        messagebox.showerror("Error", "Enter employee name.")
        return

    # Clear previous search results
    for row in employee_table.get_children():
        employee_table.delete(row)

    rows = search_employee(keyword)

    if rows:

        for row in rows:
            employee_table.insert("", tk.END, values=row)

    else:

        messagebox.showinfo(
            "Search",
            "Employee Not Found"
        )

def refresh_data():

    clear_entries()

    search_entry.delete(0, tk.END)

    load_data()

def update_count():

    count = len(employee_table.get_children())

    count_label.config(
        text=f"Total Employees : {count}"
    )

def load_data():

    for row in employee_table.get_children():
        employee_table.delete(row)

    employees = view_employees()
    if employees:
        for index, employee in enumerate(employees):
            if index % 2 == 0:
                employee_table.insert(
                "",
                tk.END,
                values=employee,
                tags=("even",)
            )

            else:
                employee_table.insert(
                "",
                tk.END,
                values=employee,
                tags=("odd",)
            )
    update_count()

def export_excel():

    employees = view_employees()

    if not employees:
        messagebox.showerror(
            "Error",
            "No employee records found."
        )
        return

    workbook = Workbook()

    sheet = workbook.active
    sheet.title = "Employees"

    # Header
    sheet.append([
        "Employee ID",
        "Name",
        "Age",
        "Department",
        "Salary"
    ])

    # Data
    for employee in employees:
        sheet.append(employee)

    workbook.save("Employee_Report.xlsx")

    messagebox.showinfo(
        "Success",
        "Employee_Report.xlsx exported successfully!"
    )
# ================= WINDOW =================

window = tk.Tk()

window.title("Employee Management System")

window.geometry("950x650")

window.configure(bg="white")

window.resizable(False, False)

title = tk.Label(
    window,
    text="EMPLOYEE MANAGEMENT SYSTEM",
    font=("Arial", 22, "bold"),
    fg="navy",
    bg="white"
)

title.pack(pady=(15, 5))

count_label = tk.Label(
    window,
    text="Total Employees : 0",
    font=("Arial", 12, "bold"),
    fg="blue",
    bg="white"
)

count_label.pack(pady=(0, 20))
# ================= LABELS =================

tk.Label(
    window,
    text="Name",
    bg="white",
    font=("Arial",12)
).place(x=40,y=80)

name_entry=tk.Entry(
    window,
    width=30,
    font=("Arial",11)
)
name_entry.place(x=170,y=80)


tk.Label(
    window,
    text="Age",
    bg="white",
    font=("Arial",12)
).place(x=40,y=120)

age_entry=tk.Entry(
    window,
    width=30,
    font=("Arial",11)
)
age_entry.place(x=170,y=120)


tk.Label(
    window,
    text="Department",
    bg="white",
    font=("Arial",12)
).place(x=40,y=160)

department_entry=tk.Entry(
    window,
    width=30,
    font=("Arial",11)
)
department_entry.place(x=170,y=160)


tk.Label(
    window,
    text="Salary",
    bg="white",
    font=("Arial",12)
).place(x=40,y=200)

salary_entry=tk.Entry(
    window,
    width=30,
    font=("Arial",11)
)
salary_entry.place(x=170,y=200)


# ================= SEARCH =================

tk.Label(
    window,
    text="Search",
    bg="white",
    font=("Arial",12)
).place(x=40,y=250)

search_entry=tk.Entry(
    window,
    width=30,
    font=("Arial",11)
)
search_entry.place(x=170,y=250)


# ================= BUTTONS =================

add_btn=tk.Button(
    window,
    text="Add",
    width=12,
    bg="#4CAF50",
    fg="white",
    font=("Arial",10,"bold"),
    command=add_data
)
add_btn.place(x=520,y=80)


update_btn=tk.Button(
    window,
    text="Update",
    width=12,
    bg="#2196F3",
    fg="white",
    font=("Arial",10,"bold"),
    command=update_data
)
update_btn.place(x=520,y=125)


delete_btn=tk.Button(
    window,
    text="Delete",
    width=12,
    bg="#F44336",
    fg="white",
    font=("Arial",10,"bold"),
    command=delete_data
)
delete_btn.place(x=520,y=170)


clear_btn=tk.Button(
    window,
    text="Clear",
    width=12,
    bg="#FF9800",
    fg="white",
    font=("Arial",10,"bold"),
    command=clear_entries
)
clear_btn.place(x=520,y=215)


search_btn=tk.Button(
    window,
    text="Search",
    width=12,
    bg="#9C27B0",
    fg="white",
    font=("Arial",10,"bold"),
    command=search_data
)
search_btn.place(x=680,y=80)

export_btn = tk.Button(
    window,
    text="Export",
    width=12,
    bg="#009688",
    fg="white",
    font=("Arial",10,"bold"),
    command=export_excel
)

export_btn.place(x=680, y=215)

reset_btn = tk.Button(
    window,
    text="Reset",
    width=12,
    bg="#795548",
    fg="white",
    font=("Arial",10,"bold"),
    command=clear_entries
)

reset_btn.place(x=680,y=170)

refresh_btn=tk.Button(
    window,
    text="Refresh",
    width=12,
    bg="#607D8B",
    fg="white",
    font=("Arial",10,"bold"),
    command=refresh_data
)
refresh_btn.place(x=680,y=125)


# ================= TABLE =================

table_frame=tk.Frame(window)
table_frame.place(x=20,y=320)


scroll_y=tk.Scrollbar(
    table_frame,
    orient=tk.VERTICAL
)
scroll_y.pack(
    side=tk.RIGHT,
    fill=tk.Y
)


columns=(
    "ID",
    "Name",
    "Age",
    "Department",
    "Salary"
)


employee_table=ttk.Treeview(
    table_frame,
    columns=columns,
    show="headings",
    height=13,
    yscrollcommand=scroll_y.set
)


scroll_y.config(
    command=employee_table.yview
)


employee_table.heading("ID",text="ID")
employee_table.heading("Name",text="Name")
employee_table.heading("Age",text="Age")
employee_table.heading("Department",text="Department")
employee_table.heading("Salary",text="Salary")


employee_table.column(
    "ID",
    width=70,
    anchor="center"
)

employee_table.column(
    "Name",
    width=200,
    anchor="center"
)

employee_table.column(
    "Age",
    width=80,
    anchor="center"
)

employee_table.column(
    "Department",
    width=220,
    anchor="center"
)

employee_table.column(
    "Salary",
    width=150,
    anchor="center"
)


employee_table.pack()
employee_table.tag_configure(
    "even",
    background="#F2F2F2"
)

employee_table.tag_configure(
    "odd",
    background="white"
)

employee_table.bind(
    "<<TreeviewSelect>>",
    select_record
)

# ================= TREEVIEW STYLE =================

style = ttk.Style()

style.theme_use("default")

style.configure(
    "Treeview",
    rowheight=28,
    font=("Arial", 10)
)

style.configure(
    "Treeview.Heading",
    font=("Arial", 11, "bold")
)

style.map(
    "Treeview",
    background=[("selected", "#4CAF50")],
    foreground=[("selected", "white")]
)


# ================= DOUBLE CLICK =================

employee_table.bind(
    "<Double-1>",
    select_record
)


# ================= SHORTCUT KEYS =================

window.bind(
    "<F5>",
    lambda event: refresh_data()
)

window.bind(
    "<Escape>",
    lambda event: clear_entries()
)


# ================= STATUS BAR =================

status_label = tk.Label(
    window,
    text="Ready",
    bg="#f0f0f0",
    fg="black",
    anchor="w",
    font=("Arial",10)
)

status_label.pack(
    side=tk.BOTTOM,
    fill=tk.X
)


def update_status(message):
    status_label.config(text=message)


# ================= OVERRIDE FUNCTIONS =================

old_add = add_data

def add_data():
    old_add()
    update_status("Employee Added Successfully")


old_update = update_data

def update_data():
    old_update()
    update_status("Employee Updated Successfully")


old_delete = delete_data

def delete_data():
    old_delete()
    update_status("Employee Deleted Successfully")


old_refresh = refresh_data

def refresh_data():
    old_refresh()
    update_status("Table Refreshed")


# ================= RECONFIGURE BUTTONS =================

add_btn.config(command=add_data)

update_btn.config(command=update_data)

delete_btn.config(command=delete_data)

refresh_btn.config(command=refresh_data)


# ================= LOAD DATA =================

load_data()

update_status("Application Started")


# ================= MAIN LOOP =================

def exit_app():

    answer = messagebox.askyesno(
        "Exit",
        "Do you want to exit?"
    )

    if answer:
        window.destroy()

window.protocol(
    "WM_DELETE_WINDOW",
    exit_app
)

window.mainloop()