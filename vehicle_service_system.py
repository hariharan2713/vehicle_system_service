import sqlite3
import hashlib
from datetime import datetime, timedelta
from reportlab.lib.pagesizes import A4
from reportlab.pdfgen import canvas

DB = "vehicle_service.db"


# ---------- DATABASE ----------
def get_db():
    return sqlite3.connect(DB)


def hash_pw(pw):
    return hashlib.sha256(pw.encode()).hexdigest()


def init_db():
    con = get_db()
    cur = con.cursor()

    cur.execute("""
    CREATE TABLE IF NOT EXISTS users (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        username TEXT UNIQUE,
        password TEXT,
        role TEXT
    )
    """)

    cur.execute("""
    CREATE TABLE IF NOT EXISTS vehicles (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        owner_name TEXT,
        vehicle_number TEXT,
        vehicle_type TEXT,
        user_id INTEGER
    )
    """)

    cur.execute("""
    CREATE TABLE IF NOT EXISTS services (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        vehicle_id INTEGER,
        description TEXT,
        cost REAL,
        service_date TEXT,
        next_service_date TEXT
    )
    """)

    cur.execute("SELECT * FROM users WHERE username='admin'")
    if not cur.fetchone():
        cur.execute(
            "INSERT INTO users VALUES (NULL,?,?,?)",
            ("admin", hash_pw("admin123"), "ADMIN")
        )

    con.commit()
    con.close()


# ---------- AUTH ----------
def login():
    u = input("Username: ")
    p = input("Password: ")

    con = get_db()
    cur = con.cursor()
    cur.execute(
        "SELECT id, role FROM users WHERE username=? AND password=?",
        (u, hash_pw(p))
    )
    row = cur.fetchone()
    con.close()

    if row:
        print("✅ Login successful")
        return row
    print("❌ Invalid login")
    return None


def register_user():
    u = input("New username: ")
    p = input("Password: ")

    con = get_db()
    cur = con.cursor()
    try:
        cur.execute(
            "INSERT INTO users VALUES (NULL,?,?,?)",
            (u, hash_pw(p), "USER")
        )
        con.commit()
        print("✅ User registered")
    except:
        print("❌ Username already exists")
    con.close()


# ---------- ADMIN ----------
def add_vehicle():
    owner = input("Owner name: ")
    number = input("Vehicle number: ")
    vtype = input("Vehicle type: ")
    uname = input("Assign to username: ")

    con = get_db()
    cur = con.cursor()
    cur.execute("SELECT id FROM users WHERE username=? AND role='USER'", (uname,))
    row = cur.fetchone()

    if not row:
        print("❌ User not found")
        con.close()
        return

    cur.execute(
        "INSERT INTO vehicles VALUES (NULL,?,?,?,?)",
        (owner, number, vtype, row[0])
    )
    con.commit()
    con.close()
    print("✅ Vehicle added")


def update_vehicle():
    con = get_db()
    cur = con.cursor()
    cur.execute("SELECT id, vehicle_number FROM vehicles")
    rows = cur.fetchall()

    for r in rows:
        print(f"ID:{r[0]} | {r[1]}")

    vid = int(input("Vehicle ID to update: "))
    new_no = input("New vehicle number: ")
    new_type = input("New vehicle type: ")

    cur.execute(
        "UPDATE vehicles SET vehicle_number=?, vehicle_type=? WHERE id=?",
        (new_no, new_type, vid)
    )
    con.commit()
    con.close()
    print("✅ Vehicle updated")


def delete_vehicle():
    vid = input("Vehicle ID to delete: ")
    con = get_db()
    cur = con.cursor()
    cur.execute("DELETE FROM vehicles WHERE id=?", (vid,))
    con.commit()
    con.close()
    print("✅ Vehicle deleted")


def add_service():
    con = get_db()
    cur = con.cursor()
    cur.execute("SELECT id, vehicle_number FROM vehicles")
    rows = cur.fetchall()

    for r in rows:
        print(f"ID:{r[0]} | {r[1]}")

    vid = int(input("Vehicle ID: "))
    desc = input("Service Description: ")
    cost = float(input("Service Cost: "))
    days = int(input("Next service after days: "))

    today = datetime.today().date()
    next_date = today + timedelta(days=days)

    cur.execute(
        "INSERT INTO services VALUES (NULL,?,?,?,?,?)",
        (vid, desc, cost, today, next_date)
    )
    con.commit()
    con.close()
    print("✅ Service added")


def admin_menu():
    while True:
        print("\nADMIN MENU")
        print("1. Add Vehicle")
        print("2. Update Vehicle")
        print("3. Delete Vehicle")
        print("4. Add Service")
        print("5. Logout")

        ch = input("Choose: ")
        if ch == "1":
            add_vehicle()
        elif ch == "2":
            update_vehicle()
        elif ch == "3":
            delete_vehicle()
        elif ch == "4":
            add_service()
        else:
            break


# ---------- USER ----------
def view_vehicles(uid):
    con = get_db()
    cur = con.cursor()
    cur.execute("SELECT id, vehicle_number FROM vehicles WHERE user_id=?", (uid,))
    rows = cur.fetchall()
    con.close()

    print("\n--- MY VEHICLES ---")
    for r in rows:
        print(f"ID:{r[0]} | {r[1]}")


def service_history(uid):
    con = get_db()
    cur = con.cursor()
    cur.execute("""
    SELECT v.vehicle_number, s.description, s.cost, s.service_date, s.next_service_date
    FROM services s
    JOIN vehicles v ON s.vehicle_id=v.id
    WHERE v.user_id=?
    """, (uid,))
    rows = cur.fetchall()
    con.close()

    print("\n--- SERVICE HISTORY ---")
    for r in rows:
        print(f"{r[0]} | {r[1]} | ₹{r[2]} | Next: {r[4]}")


def service_reminders(uid):
    today = datetime.today().date()
    limit = today + timedelta(days=7)

    con = get_db()
    cur = con.cursor()
    cur.execute("""
    SELECT v.vehicle_number, s.next_service_date
    FROM services s
    JOIN vehicles v ON s.vehicle_id=v.id
    WHERE v.user_id=? AND s.next_service_date<=?
    """, (uid, limit))
    rows = cur.fetchall()
    con.close()

    print("\n--- UPCOMING SERVICES ---")
    if not rows:
        print("No upcoming services")
    for r in rows:
        print(f"{r[0]} → Due on {r[1]}")


def export_pdf(uid):
    con = get_db()
    cur = con.cursor()
    cur.execute("""
    SELECT v.vehicle_number, s.description, s.cost, s.service_date, s.next_service_date
    FROM services s
    JOIN vehicles v ON s.vehicle_id=v.id
    WHERE v.user_id=?
    """, (uid,))
    rows = cur.fetchall()
    con.close()

    file = f"service_history_{uid}.pdf"
    c = canvas.Canvas(file, pagesize=A4)
    y = 800

    c.drawString(50, y, "Service History")
    y -= 30

    for r in rows:
        text = f"{r[0]} | {r[1]} | ₹{r[2]} | {r[4]}"
        c.drawString(50, y, text)
        y -= 20

    c.save()
    print(f"✅ PDF exported: {file}")


def user_menu(uid):
    while True:
        print("\nUSER MENU")
        print("1. View My Vehicles")
        print("2. View Service History")
        print("3. Upcoming Service Reminders")
        print("4. Export Service History to PDF")
        print("5. Logout")

        ch = input("Choose: ")
        if ch == "1":
            view_vehicles(uid)
        elif ch == "2":
            service_history(uid)
        elif ch == "3":
            service_reminders(uid)
        elif ch == "4":
            export_pdf(uid)
        else:
            break


# ---------- MAIN ----------
def main():
    init_db()
    while True:
        print("\n🚗 VEHICLE SERVICE SYSTEM")
        print("1. Login")
        print("2. Register User")
        print("3. Exit")

        ch = input("Select: ")
        if ch == "1":
            u = login()
            if u:
                uid, role = u
                admin_menu() if role == "ADMIN" else user_menu(uid)
        elif ch == "2":
            register_user()
        else:
            break


if __name__ == "__main__":
    main()
