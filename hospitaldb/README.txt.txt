HOSPITAL MANAGEMENT SYSTEM - GUI WITH MYSQL BACKEND
===================================================

This is a desktop-based Hospital Management System developed using Python's Tkinter library. It connects to a MySQL database to fetch, display, and analyze hospital-related information such as patient records, doctor details, appointments, room availability, billing, and more.

-------------------------------------
FEATURES
-------------------------------------
✔ Display all patients  
✔ Display all doctors  
✔ View appointments with doctor and patient details  
✔ Check available rooms  
✔ View patient billing details  
✔ Calculate total hospital revenue  
✔ View number of patients assigned to each doctor  
✔ Display ICU patients  
✔ Display patients aged above 30  
✔ Show the most experienced doctor  

-------------------------------------
TECHNOLOGIES USED
-------------------------------------
Programming Language: Python  
GUI Framework: Tkinter  
Database: MySQL  
Database Connector: mysql-connector-python  

-------------------------------------
REQUIREMENTS
-------------------------------------
Python 3.x  
MySQL Server  
Python Libraries:
    - mysql-connector-python
    - tkinter (built-in)

Install MySQL Connector:
    pip install mysql-connector-python

-------------------------------------
SETUP GUIDE
-------------------------------------

STEP 1: Run SQL Setup
---------------------
1. Open MySQL Workbench / Command Line.
2. Run the `hospitaldb.sql` file to create database, tables, and insert sample data.

STEP 2: Run the GUI Application
-------------------------------
1. Open the terminal in the project folder.
2. Run the application using:
       python hospital_gui.py
3. The GUI window will launch.
4. Click any button like "View Patients", "Available Rooms", etc. to view data.

-------------------------------------
FILE STRUCTURE
-------------------------------------
hospital_gui.py   → Main GUI application  
hospitaldb.sql    → SQL script to create DB and tables  
README.txt        → Project documentation  

-------------------------------------
AUTHOR
-------------------------------------
Name: Sakshi Ray  
Date: November 2025  
Project Purpose: Academic / Portfolio Development  

-------------------------------------
NOTE
-------------------------------------
- Update MySQL root password in `hospital_gui.py` if different.
- Make sure the MySQL server is running before launching the GUI.
- You can extend this application by adding record insertion, update, or delete features.

