import csv

FILENAME = "students.csv"

def add_student():
    name = input("Enter student name: ")
    roll = input("Enter roll number: ")

    math = int(input("Enter Math marks: "))
    science = int(input("Enter Science marks: "))
    english = int(input("Enter English marks: "))

    total = math + science + english
    average = round(total / 3, 2)

    if average >= 90:
        grade = "A"
    elif average >= 75:
        grade = "B"
    elif average >= 60:
        grade = "C"
    else:
        grade = "D"

    with open(FILENAME, "a", newline="") as file:
        writer = csv.writer(file)
        writer.writerow([name, roll, math, science, english, total, average, grade])

    print("\n Student record added successfully!\n")

def view_students():
    try:
        with open(FILENAME, "r") as file:
            reader = csv.reader(file)
            print("\nName | Roll | Math | Science | English | Total | Average | Grade")
            print("-" * 70)
            for row in reader:
                print(" | ".join(row))
            print()
    except FileNotFoundError:
        print("\n⚠ No records found.\n")

def main():
    while True:
        print("===== Student Grade Management System =====")
        print("1. Add Student")
        print("2. View Students")
        print("3. Exit")

        choice = input("Enter your choice: ")

        if choice == "1":
            add_student()
        elif choice == "2":
            view_students()
        elif choice == "3":
            print("\nExiting program. Goodbye!\n")
            break
        else:
            print("\n Invalid choice. Try again.\n")

main()