import sqlite3
conn =sqlite3.connect("students.db")
cursor = conn.cursor()
 # now we create the table
cursor.execute("""
CREATE TABLE IF NOT EXISTS students(
        id INTEGER PRIMARY KEY AUTOINCREMENT,
    name TEXT NOT NULL,
    age INTEGER,
    course TEXT
)
""")
conn.commit()
def add_student(name, age, course):
    cursor.execute("INSERT INTO students (name, age, course) VALUES (?, ?, ?)", (name, age, course))
    conn.commit()

def view_students():
    cursor.execute("SELECT * FROM students")
    for row in cursor.fetchall():
        print(row)

def update_student(student_id, new_course):
    cursor.execute("UPDATE students SET course = ? WHERE id = ?", (new_course, student_id))
    conn.commit()

def delete_student(student_id):
    cursor.execute("DELETE FROM students WHERE id = ?", (student_id,))
    conn.commit()

#MENU 
while True:
    print("\n--- Student Database Manager ---")
    print("1. Add Student")
    print("2. View Students")
    print("3. Update Student Course")
    print("4. Delete Student")
    print("5. Exit")

    choice = input("Enter choice: ")

    if choice == "1":
        name = input("Enter name: ")
        age = int(input("Enter age: "))
        course = input("Enter course: ")
        add_student(name, age, course)

    elif choice == "2":
        view_students()

    elif choice == "3":
        student_id = int(input("Enter student ID: "))
        new_course = input("Enter new course: ")
        update_student(student_id, new_course)

    elif choice == "4":
        student_id = int(input("Enter student ID: "))
        delete_student(student_id)

    elif choice == "5":
        break