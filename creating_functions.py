#Add student
import sqlite3
connection = sqlite3.connect("students.db")
connection.execute("PRAGMA foreign_keys = ON")
cursor = connection.cursor()

def add_student():
    student_id = int(input("Enter student id: "))
    age = int(input("Enter age: "))
    grade_level = int(input("Enter grade level: "))
    gpa = float(input("Enter GPA: "))
    major_id = int(input("Enter major ID: "))
    credits_earned = float(input("Enter credits earned: "))
    enrollment_status = int(input("Enter enrollment status: "))
    
    cursor.execute("""
        INSERT INTO Students
        (StudentID, Age, Grade_Level, GPA, Major_ID, Credits_Earned, Enrollment_Status)
        Values (?, ?, ?, ?, ?, ?, ?, ?)
    """), (student_id, age, gpa, major_id, credits_earned, enrollment_status))

    connection.commit()
    
    print("Student added")


#Update student information
import sqlite3

connection = sqlite3.connect("students.db")
connection.execute("PRAGMA foreign_keys = ON")
cursor = connection.cursor()

def update_student():
    student_id = int(input("Enter student id: "))

    age = int(input("Enter age: "))
    grade_level = int(input("Enter grade level: "))
    gpa = float(input("Enter GPA: "))
    major_id = int(input("Enter major id: "))
    credits_earned = int(input("Enter credits earned: "))
    enrollment_status = int(input("Enter enrollment status: "))

    cursor.execute("""
        UPDATE student
        SET age = %s, grade = %s, gpa = %s, major_id = %s, credits = %s, enrollment_status = %s
        WHERE student_id = %s
    """, (age, grade_level, gpa, major_id, credits_earned, student_id))

    connection.commit()

    if cursor.rowcount == 0:
        print("Student updated successfully")
    else:
        print("Student not updated")

#Delete student information
import sqlite3

connection = sqlite3.connect("students.db")
connection.execute("PRAGMA foreign_keys = ON")
cursor = connection.cursor()

def delete_student():
    student_id = int(input("Enter student id: "))

    cursor.execute("DELETE FROM students WHERE student_id = ?", (student_id,))

    student = cursor.fetchone()

    if student:
        cursor.execute("DELETE FROM students WHERE student_id = ?", (student_id,))

        connection.commit()
        print("Student deleted")
    else:
        print("Student not found")

#Reading information
import sqlite3
connection = sqlite3.connect("student.db")
connection.execute("PRAGMA foreign_keys = ON")
cursor = connection.cursor()

def read_student():
    student_id = int(input("Enter student ID: "))
    
    cursor.execute("SELECT * FROM students WHERE student_id = ?", (student_id,))
    
    student = cursor.fetchone()
    
    if student:
        print("Student found")
    else:
        print("Student not found")
