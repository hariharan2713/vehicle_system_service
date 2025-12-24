import sqlite3
import hashlib
from datetime import datetime, date

DB_NAME = "attendance.db"

def get_db():
    return sqlite3.connect(DB_NAME)

def init_db():
    conn = get_db()
    cur = conn.cursor()

    cur.execute("""
    CREATE TABLE IF NOT EXISTS shifts (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        name TEXT,
        start_time TEXT,
        end_time TEXT,
        grace_minutes INTEGER,
        half_day_minutes INTEGER,
        full_day_minutes INTEGER
    )
    """)

    cur.execute("""
    CREATE TABLE IF NOT EXISTS employees (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        name TEXT,
        department TEXT,
        shift_id INTEGER,
        pin_hash TEXT,
        role TEXT
    )
    """)

    cur.execute("""
    CREATE TABLE IF NOT EXISTS attendance (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        employee_id INTEGER,
        date TEXT,
        check_in TEXT,
        check_out TEXT,
        status TEXT,
        late_minutes INTEGER,
        overtime_minutes INTEGER
    )
    """)

    conn.commit()
    conn.close()

def hash_pin(pin):
    return hashlib.sha256(pin.encode()).hexdigest()

def time_to_minutes(t):
    h, m = map(int, t.split(":"))
    return h * 60 + m

def admin_login():
    if input("Admin PIN: ") == "admin123":
        admin_menu()
    else:
        print("Wrong PIN")

def create_shift():
    name = input("Shift name: ")
    start = input("Start time (HH:MM): ")
    end = input("End time (HH:MM): ")
    grace = int(input("Grace minutes: "))
    half_day = int(input("Half day minutes: "))

    start_m = time_to_minutes(start)
    end_m = time_to_minutes(end)
    full_day = end_m - start_m

    conn = get_db()
    cur = conn.cursor()
    cur.execute("""
    INSERT INTO shifts VALUES (NULL,?,?,?,?,?,?)
    """, (name, start, end, grace, half_day, full_day))
    conn.commit()
    conn.close()
    print("Shift created")

def add_employee():
    name = input("Employee name: ")
    dept = input("Department: ")

    conn = get_db()
    cur = conn.cursor()
    cur.execute("SELECT id,name FROM shifts")
    shifts = cur.fetchall()

    if not shifts:
        print("Create shift first")
        return

    for s in shifts:
        print(s[0], s[1])

    shift_id = int(input("Choose shift id: "))
    pin = input("Set PIN: ")

    cur.execute("""
    INSERT INTO employees VALUES (NULL,?,?,?,?,?)
    """, (name, dept, shift_id, hash_pin(pin), "EMP"))
    conn.commit()
    conn.close()
    print("Employee added")

def admin_menu():
    while True:
        print("\n1.Create Shift\n2.Add Employee\n3.Logout")
        ch = input("Choice: ")
        if ch == "1":
            create_shift()
        elif ch == "2":
            add_employee()
        else:
            break

def biometric_login():
    emp_id = int(input("Employee ID: "))
    pin = input("PIN: ")

    conn = get_db()
    cur = conn.cursor()
    cur.execute("SELECT pin_hash FROM employees WHERE id=?", (emp_id,))
    row = cur.fetchone()
    conn.close()

    if row and row[0] == hash_pin(pin):
        return emp_id
    print("Authentication failed")
    return None

def check_in():
    emp_id = biometric_login()
    if not emp_id:
        return

    now = datetime.now().strftime("%H:%M")
    today = str(date.today())

    conn = get_db()
    cur = conn.cursor()
    cur.execute("""
    INSERT INTO attendance VALUES (NULL,?,?,?,NULL,NULL,NULL,NULL)
    """, (emp_id, today, now))
    conn.commit()
    conn.close()
    print("Checked in at", now)

def check_out():
    emp_id = biometric_login()
    if not emp_id:
        return

    now = datetime.now().strftime("%H:%M")
    today = str(date.today())

    conn = get_db()
    cur = conn.cursor()
    cur.execute("""
    UPDATE attendance SET check_out=?, status='PRESENT'
    WHERE employee_id=? AND date=?
    """, (now, emp_id, today))
    conn.commit()
    conn.close()
    print("Checked out at", now)

def main():
    init_db()
    while True:
        print("\n--- ATTENDANCE SYSTEM ---")
        print("1.Admin Login")
        print("2.Check In")
        print("3.Check Out")
        print("4.Exit")
        ch = input("Select: ")

        if ch == "1":
            admin_login()
        elif ch == "2":
            check_in()
        elif ch == "3":
            check_out()
        else:
            break

if __name__ == "__main__":
    main()
