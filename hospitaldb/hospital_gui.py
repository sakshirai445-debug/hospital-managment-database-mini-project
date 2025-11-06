import tkinter as tk
from tkinter import ttk, messagebox
import mysql.connector

# Database connection
def connect_db():
    try:
        conn = mysql.connector.connect(
            host="localhost",
            user="root",
            password="Rituraj@123",  # Update if needed
            database="HospitalDB"
        )
        return conn
    except mysql.connector.Error as err:
        messagebox.showerror("Database Error", f"Error: {err}")
        return None

# Display data in treeview
def display_results(columns, data):
    for item in tree.get_children():
        tree.delete(item)

    tree["columns"] = columns
    tree["show"] = "headings"

    for col in columns:
        tree.heading(col, text=col, anchor="center")
        tree.column(col, anchor="center", width=150)

    for row in data:
        tree.insert("", tk.END, values=row)

# Queries
def view_patients():
    conn = connect_db()
    if not conn: return
    cursor = conn.cursor()
    cursor.execute("SELECT * FROM Patient")
    data = cursor.fetchall()
    display_results(["Patient ID", "Name", "Gender", "Age", "Address", "Phone"], data)
    cursor.close()
    conn.close()

def view_doctors():
    conn = connect_db()
    if not conn: return
    cursor = conn.cursor()
    cursor.execute("SELECT * FROM Doctor")
    data = cursor.fetchall()
    display_results(["Doctor ID", "Name", "Specialization", "Phone", "Experience"], data)
    cursor.close()
    conn.close()

def view_appointments():
    conn = connect_db()
    if not conn: return
    cursor = conn.cursor()
    cursor.execute("""
        SELECT a.App_ID, p.Name AS Patient, d.Name AS Doctor, a.Date, a.Time, a.Reason
        FROM Appointment a
        JOIN Patient p ON a.Patient_ID = p.Patient_ID
        JOIN Doctor d ON a.Doctor_ID = d.Doctor_ID
    """)
    data = cursor.fetchall()
    display_results(["App ID", "Patient", "Doctor", "Date", "Time", "Reason"], data)
    cursor.close()
    conn.close()

def view_available_rooms():
    conn = connect_db()
    if not conn: return
    cursor = conn.cursor()
    cursor.execute("SELECT Room_No, Room_Type, Status FROM Room WHERE Status='Available'")
    data = cursor.fetchall()
    display_results(["Room No", "Room Type", "Status"], data)
    cursor.close()
    conn.close()

def view_billing():
    conn = connect_db()
    if not conn: return
    cursor = conn.cursor()
    cursor.execute("SELECT * FROM Bill")
    data = cursor.fetchall()
    display_results(["Bill ID", "Patient ID", "Doctor Fee", "Room Charge", "Medicine Cost", "Total Amount"], data)
    cursor.close()
    conn.close()

def view_revenue():
    conn = connect_db()
    if not conn: return
    cursor = conn.cursor()
    cursor.execute("SELECT SUM(Total_Amount) AS Total_Revenue FROM Bill")
    result = cursor.fetchone()
    total = result[0] if result[0] is not None else 0
    messagebox.showinfo("Total Revenue", f"Total Revenue: ₹{total}")
    cursor.close()
    conn.close()

def view_patients_per_doctor():
    conn = connect_db()
    if not conn: return
    cursor = conn.cursor()
    cursor.execute("""
        SELECT d.Name AS Doctor, COUNT(a.Patient_ID) AS Total_Patients
        FROM Appointment a
        JOIN Doctor d ON a.Doctor_ID = d.Doctor_ID
        GROUP BY d.Name
    """)
    data = cursor.fetchall()
    display_results(["Doctor Name", "Total Patients"], data)
    cursor.close()
    conn.close()

def view_icu_patients():
    conn = connect_db()
    if not conn: return
    cursor = conn.cursor()
    cursor.execute("""
        SELECT p.Name, r.Room_No, r.Room_Type
        FROM Room r
        LEFT JOIN Patient p ON r.Patient_ID = p.Patient_ID
        WHERE r.Room_Type = 'ICU'
    """)
    data = cursor.fetchall()
    display_results(["Patient", "Room No", "Room Type"], data)
    cursor.close()
    conn.close()

def view_patients_over_30():
    conn = connect_db()
    if not conn: return
    cursor = conn.cursor()
    cursor.execute("SELECT Name, Age, Address FROM Patient WHERE Age > 30")
    data = cursor.fetchall()
    display_results(["Name", "Age", "Address"], data)
    cursor.close()
    conn.close()

def view_experienced_doctor():
    conn = connect_db()
    if not conn: return
    cursor = conn.cursor()
    cursor.execute("""
        SELECT Name, Specialization, Experience
        FROM Doctor
        WHERE Experience = (SELECT MAX(Experience) FROM Doctor)
    """)
    data = cursor.fetchall()
    display_results(["Doctor", "Specialization", "Experience"], data)
    cursor.close()
    conn.close()


root = tk.Tk()
root.title("Hospital Management System")
root.geometry("1100x670")
root.configure(bg="#ECF0F1")


sidebar = tk.Frame(root, width=200, bg="#34495E", height=600)
sidebar.pack(side=tk.LEFT, fill=tk.Y)
tk.Label(sidebar, text="DASHBOARD", bg="#34495E", fg="white", font=("Arial", 16, "bold")).pack(pady=20)

buttons = [
    ("View Patients", view_patients),
    ("View Doctors", view_doctors),
    ("View Appointments", view_appointments),
    ("Available Rooms", view_available_rooms),
    ("View Billing", view_billing),
    ("Total Revenue", view_revenue),
    ("Patients by Doctor", view_patients_per_doctor),
    ("ICU Patients", view_icu_patients),
    ("Patients Age > 30", view_patients_over_30),
    ("Most Experienced Doctor", view_experienced_doctor),
]

for text, cmd in buttons:
    tk.Button(sidebar, text=text, bg="#1ABC9C", fg="white", font=("Arial", 12),
              activebackground="#16A085", command=cmd).pack(fill=tk.X, padx=10, pady=5)


main_frame = tk.Frame(root, bg="white")
main_frame.pack(side=tk.RIGHT, fill=tk.BOTH, expand=True)

tree = ttk.Treeview(main_frame)
tree.pack(fill=tk.BOTH, expand=True, padx=10, pady=10)


style = ttk.Style()
style.configure("Treeview", font=("Arial", 11), rowheight=25)
style.configure("Treeview.Heading", font=("Arial", 12, "bold"))

root.mainloop()
