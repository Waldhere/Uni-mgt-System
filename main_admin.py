#Admin View
#Core Operation Functions
def load_data_from_file (filename): #Read the data line by line from the .txt file

    try: 
        with open(filename, 'r') as file:
            return file.readlines()

    except FileNotFoundError:
        return []
    
    except IOError:
        print(f"Error. Could not read data from {filename}. Please check file permissions and make sure disk space is sufficient.")


def load_modules(): #Specific function to return the list of valid module names
    modules = {}
    try:
        with open("modules.txt", "r") as file:
            for line in file.readlines():
                module_id, module_name = line.strip().split(",")
                modules[module_id] = module_name
    except FileNotFoundError:
        print("Error: modules.txt file not found. Please contact the administrator.")
    return modules #Return the valid module names as a variable


def save_data_to_file (filename, data): #Function to write inputted data to file

    try:
        with open(filename, 'w') as file:
                return file.writelines(data)
    
    except IOError:
        print(f"Error. Could not write data to {filename}. Please check file permissions and make sure disk space is sufficient.")


def display_data_from_file (filename): #Print the contents of the .txt file

    try:
        with open(filename, 'r') as file:
            content = (file.read())

            if content:
                print(content)
            else:
                print("No data available.")

    except FileNotFoundError:
        print("This file was not found.")
    
    except IOError:
        print(f"Error. Could not display data from {filename}. Please check file permissions and make sure disk space is sufficient.")
    

def add_course(course_id, course_name, course_credits):
    courses = load_data_from_file('courses.txt')

    for course in courses:
        if course.startswith(course_id + ","): #Find if the course ID inputted already exists in the .txt file
            print("Course ID already exists, please enter a unique course ID.")
            return

    course_record = f"{course_id},{course_name},{course_credits}\n"
    courses.append(course_record) #Append course_record to the text file
    save_data_to_file('courses.txt', courses)
    print("\nData successfully updated, returning to main menu...")


def remove_course(course_id):
    with open("courses.txt", "r") as file:
        lines = file.readlines()

    with open("courses.txt", "w") as file:
        found = False #Initialize found status as false
        for line in lines: #Iterate through each line in the .txt file
            if line.startswith(course_id + ","):
                found = True #The found course ID will not be written back into the file
            else:
                file.write(line) #Write the rest of the course ID back into the file

    if found:
        print(f"Course with ID {course_id} was removed successfully.")
    else:
        print(f"Course with ID {course_id} was not found.")


def add_student(student_id, student_name, student_course, student_contact):
    students = load_data_from_file('students.txt')

    for student in students:
        if student.startswith(student_id + ","): #Checking if the student ID already exists
            print("Student ID already exists, please enter a unique student ID.")
            return

    student_record = f"{student_id},{student_name},{student_course},{student_contact}\n"
    students.append(student_record) #Append student_record to the .txt file
    save_data_to_file('students.txt', students)
    print("Student email created and auto-assigned...")
    print("\nData successfully updated, returning to main menu...")


def remove_student(student_id):
    with open("students.txt", "r") as file:
        lines = file.readlines()

    with open("students.txt", "w") as file:
        found = False
        for line in lines:
            if line.startswith(student_id + ","):
                found = True
            else:
                file.write(line)

    if found:
        print(f"Student with ID {student_id} was removed successfully.")
    else:
        print(f"Student with ID {student_id} was not found.")


def add_lecturer(lecturer_id, lecturer_name, lecturer_course, lecturer_modules=None):
    lecturers = load_data_from_file('lecturers.txt')

    #Search for existing lecturer
    lecturer_found = False

    for i in range(len(lecturers)):
        lecturer = lecturers[i]
        if lecturer.startswith(lecturer_id + ","):
            lecturer_found = True
            fields = lecturer.strip().split(",") #Split the found line into fields

            if len(fields) >= 4: #Check if the lecturer already exists or not by identifying fields
                fields[1] = lecturer_name
                fields[2] = lecturer_course
                fields[3] = f"{lecturer_modules}\n" 
            else:
                fields.append(lecturer_modules) #Update the existing lecturer's information
            lecturers[i] = ",".join(fields)  
            break

    if not lecturer_found:
        lecturer_record = f"{lecturer_id},{lecturer_name},{lecturer_course},{lecturer_modules}\n"
        lecturers.append(lecturer_record) #Create a new record if lecturer does not exist

    save_data_to_file('lecturers.txt', lecturers)
    print("\nLecturer data successfully updated. Returning to main menu...")


def remove_lecturer(lecturer_id):
    with open("lecturers.txt", "r") as file:
        lines = file.readlines()
    
    with open("lecturers.txt", "w") as file:
        found = False
        for line in lines:
            if line.startswith(lecturer_id + ","):
                found = True
            else:
                file.write(line)
    
    if found:
        print(f"Lecturer with ID {lecturer_id} was removed successfully.")
    else:
        print(f"Lecturer with ID {lecturer_id} was not found.")
    

def generate_report_student():
    students = load_data_from_file('students.txt')
    return len(students[1:]) #Skip the header line to show accurate amount


def generate_report_faculty():
    lecturers = load_data_from_file('lecturers.txt')
    return len(lecturers[1:]) #Skip the header line to show accurate amount


def generate_report_course():
    courses = load_data_from_file('courses.txt')
    return len(courses[1:]) #Skip the header line to show accurate amount


#Input Validation Functions

def validate_student_id(student_id): #Validate the student ID format (S1XX)
    if student_id.startswith('S1') and len(student_id) == 4 and student_id[1:].isdigit():
        return True
    else:
        print("Invalid Student ID. Please enter the correct format (S1XX).")
        return False
    
def validate_lecturer_id(lecturer_id): #Validate the lecturer ID format (L1XX)
    if lecturer_id.startswith('L1') and len(lecturer_id) == 4 and lecturer_id[1:].isdigit():
        return True
    else:
        print("Invalid Lecturer ID. Please enter the correct format (L1XX).")
        return False
    
def validate_course_id(course_id): #Validate the course ID format (e.g CS101, IT101)
    if len(course_id) == 5 and course_id[:2].isalpha() and course_id[2:].isdigit():
        return True
    else:
        print("Invalid Course ID. Please enter the correct format (e.g CS101, IT101).")
        return False

def validate_course_credits(course_credits): #Validate that the course credit inputted is a number
    if course_credits.isdigit():
        return True
    else:
        print("Please enter a valid amount of course credits.")
        return False

def get_valid_courses(): #To get the list of valid course IDs from courses.txt
    valid_courses = set()

    try:
        with open("courses.txt", "r") as file:
            lines = file.readlines()[1:]  # Skip the header
            for line in lines:
                course_id = line.split(",")[0].strip()  # Extract the valid course IDs
                valid_courses.add(course_id)

    except FileNotFoundError:
        print("Error: courses.txt file not found.")
    except IOError:
        print("Error reading courses.txt. Please check file permissions and disk space.")

    return valid_courses #Return valid_courses as variable to be used outside the function

def validate_module_id(module_id): #Function to validate the proper module ID format
    if len(module_id) == 6 and module_id[:3].isalpha() and module_id[3:].isdigit(): #Validate the module ID format (CSS101, IDB101, etc.)
        return True
    else:
        print("Invalid input. Please enter the correct format (e.g CSS101, IAI101).")
        return False


#Prompt Functions for the main menu

def course_prompt_add():
    display_data_from_file('courses.txt')

    while True:
        course_id = input("\nEnter Course ID: ")

        if validate_course_id(course_id):
            break

    while True:
        course_name = input("Enter Course Name: ").strip()
        if course_name:
            break #Break the loop if user inputs any course name
        else:
            print("Course name cannot be left blank.")

    while True:
        course_credits = input("Enter Course Credits: ")
        
        if validate_course_credits(course_credits):
            break

    add_course(course_id, course_name, course_credits)

def course_prompt_remove():
    display_data_from_file('courses.txt')
    course_id = input("\nEnter the Course ID to remove: ")
    remove_course(course_id)
    
def student_prompt_add():
    display_data_from_file('students.txt')

    while True:
        student_id = input("Enter Student ID: ")

        if validate_student_id(student_id):
            break #Exit loop if input is valid

    while True:
        student_name = input("Enter Student Name: ").strip()
        if student_name:
            break #Break the loop if user inputs any name
        else:
            print("Student name cannot be left blank.")

    valid_courses = get_valid_courses() #Get the list of valid courses

    while True:
        student_course = input("Enter Student Course ID: ").strip()
        if student_course in valid_courses:
            break #Exit loop if input is valid
        else:
            print("Invalid Course ID. Please enter a valid Course ID.")

    student_contact = f"{student_id}@gmail.com" #Auto-assign the student's institution email based on student ID

    add_student(student_id, student_name, student_contact, student_course)

def student_prompt_remove():
    display_data_from_file('students.txt')
    student_id = input("\nEnter the Student ID to remove: ")
    remove_student(student_id)

def lecturer_prompt_add():
    display_data_from_file('lecturers.txt')
    lecturer_id = input("\nEnter Lecturer ID: ")

    if not validate_lecturer_id(lecturer_id):
        return

    lecturers = load_data_from_file('lecturers.txt') #Load the data from the lecturers.txt file
    lecturer_exists = False

    for lecturer in lecturers: #Check if the lecturer exists
        if lecturer.startswith(lecturer_id + ","):
            lecturer_exists = True
            break

    if lecturer_exists:
        print(f"\nLecturer ID {lecturer_id} already exists. You will be updating their information.")
    else:
        print(f"\nLecturer ID {lecturer_id} does not exist. You will be adding a new lecturer.")

    while True:
        lecturer_name = input("Enter Lecturer Name: ").strip()
        if lecturer_name:
            break
        else:
            print("Lecturer name cannot be left blank.")

    while True:
        valid_courses = get_valid_courses()    #Used to get all the valid courses available
        lecturer_course = input("Enter Lecturer Course: ")

        if lecturer_course in valid_courses:
            break
        else: 
            print("Please enter a valid course ID.")
        
    while True:
        modules = load_modules() #Load the list of valid modules
        lecturer_modules = input("Enter Lecturer Modules (separate with semicolons if multiple): ").strip()

        inputted_modules = lecturer_modules.split(';') #Split the inputted modules into a list separated by semicolon
        invalid_modules = [module for module in inputted_modules if module not in modules] #Check and verify each module
        
        if not invalid_modules:
            break
        else: #Shows the user which module ID is problematic and reprompts for another input
            print(f"Invalid module ID entered [{invalid_modules}]. Please recheck that the module exists and try again.")

    add_lecturer(lecturer_id, lecturer_name, lecturer_course, lecturer_modules)

def lecturer_prompt_remove():
    display_data_from_file('lecturers.txt')
    lecturer_id = input("\nEnter the Lecturer ID to remove: ")
    remove_lecturer(lecturer_id)

def generate_report_all():
    print("Report Generated.\n")
    print("Total active courses:", generate_report_course())
    print("Total active students:", generate_report_student())
    print("Total active lecturers:", generate_report_faculty())
    print("\nReturning to main menu...")

def view_all_data():
    print("Displaying all data...")
    print("\n--------------------Course Data--------------------\n")
    display_data_from_file('courses.txt')
    print("\n--------------------Student Data--------------------\n")
    display_data_from_file('students.txt')
    print("\n--------------------Lecturer Data--------------------\n")
    display_data_from_file('lecturers.txt')
    print("\nReturning to main menu...")


def add_module_prompt(): # Function to add a new module

    print("\nAdd a New Module")
    new_module_id = input("Enter the new Module ID (6 alphanumeric characters): ").strip().upper()

    if not validate_module_id(new_module_id):
        return

    new_module_name = input("Enter the module name: ").strip()

    # Check if module already exists
    modules = load_modules()
    if new_module_id in modules:
        print(f"Module {new_module_id} already exists.")
        return

    try:
        with open("modules.txt", "a") as file:
            file.write(f"{new_module_id},{new_module_name}\n") #Append the new module to the text file
        print(f"Module {new_module_id} - {new_module_name} added successfully.")

    except Exception as e: #Catches the exception and assigns it to e
        print(f"Error: {e}") #Displays the exception to the user



#Admin Menu
def admin_menu():
    while True: #Will continuously prompt the user until valid number is entered
        print("\nWelcome to the Admin View!")
        print(  "\nPlease select the operation you would like to perform:\n"+
                "1. Add Course\n"+
                "2. Remove Course\n"+ 
                "3. Add Student\n"+
                "4. Remove Student\n"+
                "5. Add / Update Lecturer\n"+
                "6. Remove Lecturer\n"+
                "7. Generate Report\n"+
                "8. View All Data\n"+
                "9. Add Module\n"+
                "0. Back to main menu")

        try:
            inputValue = int(input("\nEnter the operation number that you want to perform: "))
        
        except ValueError:
            print("Invalid input, please enter a valid operation number.")
            continue

        print("")

        if inputValue == 1:
            course_prompt_add()

        elif inputValue == 2:
            course_prompt_remove()

        elif inputValue == 3:
            student_prompt_add()

        elif inputValue == 4:
            student_prompt_remove()

        elif inputValue == 5:
            lecturer_prompt_add()

        elif inputValue == 6:
            lecturer_prompt_remove()

        elif inputValue == 7:
            generate_report_all()

        elif inputValue == 8:
            view_all_data()

        elif inputValue == 9:
            add_module_prompt()

        elif inputValue == 0:
            print("Returning to main menu...\n")
            break
        
        else:
            print("Invalid input, please enter a valid operation number.")