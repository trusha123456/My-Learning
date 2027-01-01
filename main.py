
import sqlite3

db_path = "/storage/emulated/0/students.db"

con = sqlite3.connect(db_path)
cur = con.cursor()

cur.execute("""
CREATE TABLE IF NOT EXISTS students (
    id INTEGER PRIMARY KEY,
    name TEXT,
    age INTEGER,
    course TEXT,
    email TEXT
)
""")

while True:
    print("\n===== STUDENT MANAGEMENT SYSTEM =====")
    print("1. Add Student")
    print("2. View Students")
    print("3. Search Student")
    print("4. Update Student")
    print("5. Delete Student")
    print("6. Exit")

    choice = input("Enter Your Choice: ")

    if choice == "1":
        sid = int(input("Enter ID: "))
        name = input("Enter Name: ")
        age = int(input("Enter Age: "))
        course = input("Enter Course: ")
        email = input("Enter Email: ")

        cur.execute(
            "INSERT INTO students VALUES (?, ?, ?, ?, ?)",
            (sid, name, age, course, email)
        )
        con.commit()
        print("Student Added Successfully!")

    elif choice == "2":
        cur.execute("SELECT * FROM students")
        for row in cur.fetchall():
            print(row)

    elif choice == "3":
        sid = int(input("Enter ID: "))
        cur.execute("SELECT * FROM students WHERE id=?", (sid,))
        print(cur.fetchone())

    elif choice == "4":
        sid = int(input("Enter ID: "))
        name = input("Enter New Name: ")

        cur.execute(
            "UPDATE students SET name=? WHERE id=?",
            (name, sid)
        )
        con.commit()
        print("Student Updated!")

    elif choice == "5":
        sid = int(input("Enter ID: "))

        cur.execute("DELETE FROM students WHERE id=?", (sid,))
        con.commit()
        print("Student Deleted!")

    elif choice == "6":
        print("Thank You!")
        break

    else:
        print("Invalid Choice!")

con.close()
