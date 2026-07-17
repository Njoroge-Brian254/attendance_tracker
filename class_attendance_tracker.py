class Name:
    def __init__(self, first_name, last_name):
        self.first_name = first_name
        self.last_name = last_name
    def show_name(self):
        return f"{self.first_name} {self.last_name}"
class Admission:
    def __init__(self, student_course, student_id):
        self.student_course = student_course
        self.student_id = student_id
    def show_admission(self):
        return f"Student Course: {self.student_course}, Student ID: {self.student_id}"
name_list = []
admission_list = []
admission_count = 0
while True:
        print("\n1.Add name")
        print("2.Add admission")
        print("3.Show names")
        print("4.Show admissions")
        print("5.Exit")
        choice = input("Enter your choice: ")
        if choice == '1':
             first_name = input("Enter first name: ")
             last_name = input("Enter last name: ")
             name = Name(first_name, last_name)
             name_list.append(name)
             print(name.show_name())
        elif choice == '2':
            student_course= input("Enter student course: ")
            student_id = input("Enter student ID: ")
            admission = Admission(student_course, student_id)
            admission_list.append(admission)
            admission_count += 1
            print(admission.show_admission())
            print(f"Total admissions: {admission_count}")
        elif choice == '3':
             for name in name_list:
                 print(name.show_name())
        elif choice == '4':
            for admission in admission_list:
                 print(admission.show_admission())
        elif choice == '5':
            break
        else:
            print("Invalid") 