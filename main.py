from excel_export import export_to_excel
import json
import os

FILE_NAME = "students.json"


# Load data from JSON
def load_data():
    if os.path.exists(FILE_NAME):
        with open(FILE_NAME, "r") as file:
            return json.load(file)
    return {}


# Save data to JSON
def save_data(data):
    with open(FILE_NAME, "w") as file:
        json.dump(data, file, indent=4)


# Add new student
def add_student(data):
    roll = input("Enter Roll Number: ")

    if roll in data:
        print("Student already exists!")
        return

    name = input("Enter Student Name: ")

    data[roll] = {
        "name": name,
        "marks": 0
    }

    save_data(data)
    print("Student added successfully!")


# Upload marks using roll number
def upload_marks(data):
    roll = input("Enter Roll Number: ")

    if roll in data:
        print(f"Student Name : {data[roll]['name']}")

        marks = int(input("Enter Marks: "))
        data[roll]["marks"] = marks

        save_data(data)

        print("Marks uploaded successfully!")

    else:
        print("Roll Number not found!")


# Bulk upload marks
def bulk_upload_marks(data):

    if not data:
        print("No students found!")
        return

    print("\n===== BULK MARKS UPLOAD =====")

    for roll, details in data.items():

        print("\n----------------------")
        print(f"Roll No : {roll}")
        print(f"Name    : {details['name']}")

        marks = int(input("Enter Marks: "))

        data[roll]["marks"] = marks

    save_data(data)

    print("\nAll marks uploaded successfully!")


# View all results
def view_students(data):

    if not data:
        print("No records found!")
        return

    print("\n========== RESULTS ==========")

    for roll, details in data.items():

        print(
            f"Roll No: {roll} | "
            f"Name: {details['name']} | "
            f"Marks: {details['marks']}"
        )


# Search student
def search_student(data):

    roll = input("Enter Roll Number: ")

    if roll in data:

        print("\nStudent Found")
        print(f"Roll No : {roll}")
        print(f"Name    : {data[roll]['name']}")
        print(f"Marks   : {data[roll]['marks']}")

    else:
        print("Student not found!")


# Update marks
def update_marks(data):

    roll = input("Enter Roll Number: ")

    if roll in data:

        print(f"Current Marks : {data[roll]['marks']}")

        new_marks = int(input("Enter New Marks: "))

        data[roll]["marks"] = new_marks

        save_data(data)

        print("Marks updated successfully!")

    else:
        print("Student not found!")


# Delete student
def delete_student(data):

    roll = input("Enter Roll Number: ")

    if roll in data:

        del data[roll]

        save_data(data)

        print("Student deleted successfully!")

    else:
        print("Student not found!")


# Main Menu
def main():

    data = load_data()

    while True:

        print("\n")
        print("====================================")
        print("     STUDENT RESULT MANAGER")
        print("====================================")
        print("1. Add Student")
        print("2. Upload Marks")
        print("3. Bulk Upload Marks")
        print("4. View All Results")
        print("5. Search Student")
        print("6. Update Marks")
        print("7. Delete Student")
        print("8. Export to Excel")
        print("9. Exit")

        choice = input("Enter your choice: ")

        if choice == "1":
            add_student(data)

        elif choice == "2":
            upload_marks(data)

        elif choice == "3":
            bulk_upload_marks(data)

        elif choice == "4":
            view_students(data)

        elif choice == "5":
            search_student(data)

        elif choice == "6":
            update_marks(data)

        elif choice == "7":
            delete_student(data)

        elif choice == "8":
            export_to_excel(data)
        
        elif choice == "9":
            print("Thank you for using Student Result Manager.")
            break

        else:
            print("Invalid choice! Please try again.")


if __name__ == "__main__":
    main()