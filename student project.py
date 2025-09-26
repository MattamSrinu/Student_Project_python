class StudentClass:
    classes = {}

    def __init__(self, name):
        self.name = name
        self.studentList = []
        StudentClass.classes[name] = self


class Student:
    student_dictionary = {}
    school_name = "XYZ"

    def __init__(self):
        self.roll_no = input("\nEnter the student Roll Number: ")
        self.name = input("Enter the student name: ")
        self.phone_number = input("Enter the student Phone Number: ")
        self.address = input("Enter the student Address: ")
        student_class = input("Enter the student class (Ex:1 2 3 ...): ")

        if student_class in StudentClass.classes:
            StudentClass.classes[student_class].studentList.append(self)
        else:
            new_class = StudentClass(student_class)
            new_class.studentList.append(self)

        self.student_class = StudentClass.classes[student_class]
        Student.student_dictionary[self.roll_no] = self

        print("\nStudent Added Successfully")
        self.getStudent()

    def getStudent(self):
        print("\n---STUDENT DETAILS---")
        print("\tRoll Number:", self.roll_no)
        print("\tName:", self.name)
        print("\tPhone Number:", self.phone_number)
        print("\tAddress:", self.address)
        print("\tClass:", self.student_class.name)
        print("\tSchool Name:", Student.school_name)

    def updateStudent(self):
        print("\nSelect option to update student details")
        print("\t1) Change Student Name")
        print("\t2) Change Student Phone Number")
        print("\t3) Change Student Address")
        print("\t4) Change Student Class")
        option = input("Enter option: ")

        if option == "1":
            self.name = input("Enter new student name: ")
            print("Student name updated successfully.")
        elif option == "2":
            self.phone_number = input("Enter new student phone number: ")
            print("Student phone number updated successfully.")
        elif option == "3":
            self.address = input("Enter new student address: ")
            print("Student address updated successfully.")
        elif option == "4":
            new_class = input("Enter new class name: ")
            self.student_class.studentList.remove(self)
            if new_class in StudentClass.classes:
                self.student_class = StudentClass.classes[new_class]
                self.student_class.studentList.append(self)
            else:
                add_class = StudentClass(new_class)
                self.student_class = add_class
                add_class.studentList.append(self)
            print("Student class updated successfully.")
        else:
            print("Invalid option.")

        self.getStudent()

    @classmethod
    def updateSchoolName(cls, new_school_name):
        cls.school_name = new_school_name

    @classmethod
    def getTotalStudentCount(cls):
        return len(cls.student_dictionary)


def main():
    print(f"\n----Welcome To {Student.school_name} School----\n")
    print("1) Get Student Details")
    print("2) Add New Student")
    print("3) Remove Student")
    print("4) Update Student Details")
    print("5) Change School Name")
    print("6) Get Total Number Of Students")
    print("7) Get All Student Details")
    print("8) Get Students by Class")

    option = input("\nEnter any option: ")

    if option == "1":
        roll_no = input("Enter the Roll Number of a Student: ")
        student = Student.student_dictionary.get(roll_no)
        if student:
            student.getStudent()
        else:
            print("Wrong Roll Number entered.")

    elif option == "2":
        Student()

    elif option == "3":
        roll_no = input("Enter the Roll Number of a Student: ")
        student = Student.student_dictionary.pop(roll_no, None)
        if student:
            student.student_class.studentList.remove(student)
            print(f"Student {roll_no} deleted successfully.")
        else:
            print("No student found with this Roll Number.")

    elif option == "4":
        roll_no = input("Enter the Roll Number of a Student: ")
        student = Student.student_dictionary.get(roll_no)
        if student:
            student.updateStudent()
        else:
            print("Wrong Roll Number entered.")

    elif option == "5":
        new_school_name = input("Enter the new School Name: ")
        Student.updateSchoolName(new_school_name)
        print("School name updated successfully.")

    elif option == "6":
        print("Total Number Of Students:", Student.getTotalStudentCount())

    elif option == "7":
        if Student.student_dictionary:
            print(f"Total Students: {Student.getTotalStudentCount()}")
            for i, student in enumerate(Student.student_dictionary.values(), start=1):
                print(f"\nStudent {i}:")
                student.getStudent()
        else:
            print("No students in school.")

    elif option == "8":
        class_name = input("Enter the Class Name: ")
        students_class = StudentClass.classes.get(class_name)
        if students_class and students_class.studentList:
            print(f"\nStudents in class {class_name}:")
            for i, student in enumerate(students_class.studentList, start=1):
                print(f"\nStudent {i}:")
                student.getStudent()
        else:
            print("No students found in this class.")


if __name__ == "__main__":
    option = "y"
    while option.lower() == "y":
        main()
        option = input("\nDo you want to continue? (y/n): ")

