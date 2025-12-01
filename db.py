import mysql.connector

# ---------- DB CONNECTION ----------
def get_connection():
    return mysql.connector.connect(
        host="localhost",
        user="root",    # change if needed
        password="",  # change if needed
        database="testdb"     # make sure this DB already exists
    )

# ---------- SETUP: CREATE TABLE & INSERT SAMPLE DATA ----------
def setup_database():
    conn = get_connection()
    cur = conn.cursor()

    cur.execute("""
        CREATE TABLE IF NOT EXISTS students (
            roll_no INT PRIMARY KEY,
            name VARCHAR(50),
            marks INT
        )
    """)

    # insert some initial records if table is empty
    cur.execute("SELECT COUNT(*) FROM students")
    count = cur.fetchone()[0]
    if count == 0:
        data = [
            (1, "Alice", 85),
            (2, "Bob", 78),
            (3, "Charlie", 92),
        ]
        cur.executemany(
            "INSERT INTO students (roll_no, name, marks) VALUES (%s, %s, %s)",
            data
        )  # parameterized insert [web:235][web:236][web:241]
        conn.commit()

    cur.close()
    conn.close()

# ---------- CRUD OPERATIONS ----------
def add_student():
    roll = int(input("Enter roll number: "))
    name = input("Enter name: ")
    marks = int(input("Enter marks: "))

    conn = get_connection()
    cur = conn.cursor()
    cur.execute(
        "INSERT INTO students (roll_no, name, marks) VALUES (%s, %s, %s)",
        (roll, name, marks)
    )
    conn.commit()
    print("Record added.")
    cur.close()
    conn.close()

def update_marks():
    roll = int(input("Enter roll number to update: "))
    marks = int(input("Enter new marks: "))

    conn = get_connection()
    cur = conn.cursor()
    cur.execute(
        "UPDATE students SET marks = %s WHERE roll_no = %s",
        (marks, roll)
    )  # parameterized update [web:241]
    conn.commit()
    if cur.rowcount == 0:
        print("No such roll number.")
    else:
        print("Marks updated.")
    cur.close()
    conn.close()

def delete_student():
    roll = int(input("Enter roll number to delete: "))

    conn = get_connection()
    cur = conn.cursor()
    cur.execute(
        "DELETE FROM students WHERE roll_no = %s",
        (roll,)
    )
    conn.commit()
    if cur.rowcount == 0:
        print("No such roll number.")
    else:
        print("Record deleted.")
    cur.close()
    conn.close()

def search_student():
    roll = int(input("Enter roll number to search: "))

    conn = get_connection()
    cur = conn.cursor()
    cur.execute(
        "SELECT roll_no, name, marks FROM students WHERE roll_no = %s",
        (roll,)
    )
    row = cur.fetchone()
    if row:
        print(f"Roll: {row[0]}, Name: {row[1]}, Marks: {row[2]}")
    else:
        print("No such student.")
    cur.close()
    conn.close()

def show_all():
    conn = get_connection()
    cur = conn.cursor()
    cur.execute("SELECT roll_no, name, marks FROM students")
    rows = cur.fetchall()
    print("\nAll Students:")
    for r in rows:
        print(f"Roll: {r[0]}, Name: {r[1]}, Marks: {r[2]}")
    cur.close()
    conn.close()

# ---------- MAIN MENU ----------
def main():
    setup_database()  # create table + insert initial data
    while True:
        print("\n1. Show all students")
        print("2. Add new record")
        print("3. Update marks")
        print("4. Delete a record")
        print("5. Search by roll number")
        print("6. Exit")
        choice = input("Enter choice: ")

        if choice == "1":
            show_all()
        elif choice == "2":
            add_student()
        elif choice == "3":
            update_marks()
        elif choice == "4":
            delete_student()
        elif choice == "5":
            search_student()
        elif choice == "6":
            break
        else:
            print("Invalid choice.")

if __name__ == "__main__":
    main()
