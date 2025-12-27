import sqlite3

def connect_db():
    return sqlite3.connect("students.db")

def add_student():
    name = input("Enter Name: ")
    student_class = input("Enter Class: ")
    school = input("Enter School: ")
    address = input("Enter Address: ")

    conn = connect_db()
    cur = conn.cursor()

    cur.execute(
        "INSERT INTO students (name, class, school, address) VALUES (?, ?, ?, ?)",
        (name, student_class, school, address)
    )

    conn.commit()
    conn.close()
    print("Student added successfully")

def view_students():
    conn = connect_db()
    cur = conn.cursor()

    cur.execute("SELECT * FROM students")
    rows = cur.fetchall()

    print("\nStudent History:")
    for row in rows:
        print(row)

    conn.close()

def delete_student():
    student_id = input("Enter Student ID to remove: ")

    conn = connect_db()
    cur = conn.cursor()

    cur.execute("DELETE FROM students WHERE id = ?", (student_id,))
    conn.commit()
    conn.close()

    print("Student removed successfully")

while True:
    print("\n1. Add Student")
    print("2. View History")
    print("3. Remove Student")
    print("4. Exit")

    choice = input("Choose option: ")

    if choice == "1":
        add_student()
    elif choice == "2":
        view_students()
    elif choice == "3":
        delete_student()
    elif choice == "4":
        break
    else:
        print("Invalid choice")
