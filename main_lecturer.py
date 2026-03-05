import datetime


# Function to load enrollment data and map students to their enrolled modules
def load_enrollments(file_name="enrollments.txt"):
    enrollments = {}
    try:
        with open(file_name, "r") as file:
            for line in file:
                student_id, modules = line.strip().split(",")
                enrollments[student_id.strip()] = set(modules.split(";"))
    except FileNotFoundError:
        print("Error: enrollments.txt file not found. Please contact the administrator.")
    return enrollments


# Function to load lecturer module data
def load_lecturer_modules():
    lecturer_modules = {}
    try:
        with open("lecturers.txt", "r") as file:
            for line in file.readlines()[1:]:  # Skip header
                id_, name, _, modules = line.strip().split(",")
                lecturer_modules[id_] = set(modules.split(";"))
    except FileNotFoundError:
        print("Error: lecturers.txt file not found. Please contact the administrator.")
    return lecturer_modules


# Function to load module data
def load_modules():
    modules = {}
    try:
        with open("modules.txt", "r") as file:
            for line in file.readlines():
                module_id, module_name = line.strip().split(",")
                modules[module_id] = module_name
    except FileNotFoundError:
        print("Error: modules.txt file not found. Please contact the administrator.")
    return modules


# Function to validate module ID format
def validate_module_id(module_id):
    if len(module_id) == 6 and module_id[:3].isalpha() and module_id[3:].isdigit():
        return True
    else:
        print("Invalid input. Please enter the correct format (e.g CSS101, IAI101).")
        return False


# Function to view assigned modules for the lecturer
def view_assigned_modules(lecturer_id):
    print("\nView Assigned Modules")
    lecturer_modules = load_lecturer_modules()

    if lecturer_id not in lecturer_modules:
        print("Lecturer ID not found.")
        return

    print("Options:")
    print("1. View your own modules")
    print("2. View all lecturers' modules")
    choice = input("Enter your choice (1-2): ").strip()

    if choice == "1":
        # View only the logged-in lecturer's modules
        assigned_modules = lecturer_modules[lecturer_id]
        print(f"Modules assigned to you ({lecturer_id}): {', '.join(assigned_modules)}")
    elif choice == "2":
        # View all lecturers and their modules
        print("All Lecturers and their Modules:")
        for id_, modules in lecturer_modules.items():
            print(f"LecturerID: {id_}, Modules: {', '.join(modules)}")
    else:
        print("Invalid choice. Please select a valid option.")


# Function to add a new module (only for L101)
def add_module(lecturer_id):
    if lecturer_id != "L101":
        print("You are not authorized to add modules.")
        return

    print("\nAdd a New Module")
    new_module_id = input("Enter the new Module ID (6 alphanumeric characters): ").strip().upper()

    if not validate_module_id(new_module_id):
        return

    new_module_name = input("Enter the new Module Name: ").strip()

    # Check if module already exists
    modules = load_modules()
    if new_module_id in modules:
        print(f"Module {new_module_id} already exists.")
        return

    try:
        with open("modules.txt", "a") as file:
            file.write(f"{new_module_id},{new_module_name}\n")
        print(f"Module {new_module_id} - {new_module_name} added successfully.")
    except Exception as e:
        print(f"Error: {e}")


# Function to record grades
def record_grades(lecturer_id):
    print("\nRecord Grades")
    enrollments = load_enrollments()
    lecturer_modules = load_lecturer_modules()

    if lecturer_id not in lecturer_modules:
        print("Lecturer ID not found.")
        return

    assigned_modules = lecturer_modules[lecturer_id]
    print(f"Before recording grades, these are the modules you are assigned to: {', '.join(assigned_modules)}")

    student_id = input("Enter Student ID: ").strip()
    if student_id not in enrollments:
        print("Student ID not found in enrollments.")
        return

    print(f"Enrolled modules: {', '.join(enrollments[student_id])}")
    module_id = input("Enter Module ID: ").strip()
    if module_id not in enrollments[student_id]:
        print("Student is not enrolled in this module.")
        return
    if module_id not in assigned_modules:
        print("You are not assigned to this module. Cannot record grades.")
        return

    # Check if the grade already exists for this student and module
    try:
        with open("grades.txt", "r", encoding = 'utf-8') as file:
            for line in file:
                line = line.strip()
                if line:  # Skip empty lines
                    parts = line.split(",")
                    if len(parts) != 4:  # Ensure there are 4 values: student_id, module_id, grade, lecturer_id
                        print(f"{line}")
                        continue  # Skip malformed lines
                    existing_student_id, existing_module_id, _, _ = parts
                    if existing_student_id == student_id and existing_module_id == module_id:
                        print("Grade already recorded for this student and module.")
                        return
    except FileNotFoundError:
        pass  # If the file doesn't exist, we just proceed with writing the grade

    grade = input("Enter Grade (A, B, C, etc.): ").strip().upper()
    if grade not in ["A", "B", "C", "D", "F", "A+", "B+", "C+", "A-", "B-", "C-"]:
        print("Invalid grade. Please enter a valid grade.")
        return

    try:
        with open("grades.txt", "a") as file:
            file.write(f"{student_id},{module_id},{grade},{lecturer_id}\n")
        print("Grade recorded successfully.")
    except Exception as e:
        print(f"Error: {e}")


# Function to track attendance
def track_attendance(lecturer_id):
    print("\nTrack Attendance")
    enrollments = load_enrollments()
    lecturer_modules = load_lecturer_modules()

    if lecturer_id not in lecturer_modules:
        print("Lecturer ID not found.")
        return

    assigned_modules = lecturer_modules[lecturer_id]
    print(f"Before tracking attendance, these are the modules you are assigned to: {', '.join(assigned_modules)}")

    student_id = input("Enter Student ID: ").strip()
    if student_id not in enrollments:
        print("Student ID not found in enrollments.")
        return

    print(f"Enrolled modules: {', '.join(enrollments[student_id])}")
    module_id = input("Enter Module ID: ").strip()
    if module_id not in enrollments[student_id]:
        print("Student is not enrolled in this module.")
        return
    if module_id not in assigned_modules:
        print("You are not assigned to this module. Cannot track attendance.")
        return

    status = input("Enter Attendance Status (Present/Absent): ").strip().capitalize()
    if status not in ["Present", "Absent"]:
        print("Invalid attendance status.")
        return

    current_datetime = datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    try:
        with open("attendance.txt", "a") as file:
            file.write(f"{student_id},{module_id},{status},{lecturer_id},{current_datetime}\n")
        print("Attendance recorded successfully.")
    except Exception as e:
        print(f"Error: {e}")


# Function to view student grades
def view_student_grades(lecturer_id):
    print("\nView Student Grades")
    module_id = input("Enter Module ID: ").strip()
    if not validate_module_id(module_id):
        return

    lecturer_modules = load_lecturer_modules()
    if lecturer_id not in lecturer_modules or module_id not in lecturer_modules[lecturer_id]:
        print("You are not assigned to this module, or this module does not exist. Cannot view grades.")
        return

    try:
        with open("grades.txt", "r") as file:
            found = False
            for line in file:
                parts = line.strip().split(",")
                if len(parts) == 4:  # student_id, module_id, grade, lecturer_id
                    student_id, mod_id, grade, l_id = parts
                    if mod_id == module_id and l_id == lecturer_id:
                        print(f"Student ID: {student_id}, Grade: {grade}")
                        found = True
            if not found:
                print("No grades recorded for this module by you.")
    except FileNotFoundError:
        print("Error: grades.txt file not found.")
    except Exception as e:
        print(f"Error: {e}")


# Function to view student list for a module
def view_student_list(lecturer_id):
    print("\nView Student List")
    module_id = input("Enter Module ID: ").strip()
    if not validate_module_id(module_id):
        return

    lecturer_modules = load_lecturer_modules()
    if lecturer_id not in lecturer_modules or module_id not in lecturer_modules[lecturer_id]:
        print("You are not assigned to this module, or this module does not exist. Cannot view student list.")
        return

    try:
        with open("enrollments.txt", "r") as file:
            found = False
            for line in file:
                student_id, modules = line.strip().split(",")
                if module_id in modules.split(";"):
                    print(f"Student ID: {student_id}")
                    found = True
            if not found:
                print("No students enrolled in this module.")
    except FileNotFoundError:
        print("Error: enrollments.txt file not found.")
    except Exception as e:
        print(f"Error: {e}")

# Program login function
def validate_lecturer_id_in_file():
    valid_ids = set()

    # Load valid lecturer IDs from lecturers.txt
    try:
        with open("lecturers.txt", "r") as file:
            lines = file.readlines()[1:]  # Skip the header
            valid_ids = {line.split(",")[0].strip() for line in lines}

    except FileNotFoundError:
        print("Error: lecturers.txt file not found.")
        return None  # Return None to indicate failure

    except IOError:
        print("Error reading the lecturers.txt file. Please check permissions.")
        return None  # Return None to indicate failure

    # Prompt for a valid lecturer ID
    while True:
        lecturer_id = input("Enter your Lecturer ID (e.g., L1XX): ").strip()
        if lecturer_id in valid_ids:
            return lecturer_id  # Return the valid lecturer ID
        else:
            print("Invalid Lecturer ID. Please enter an ID that exists in the system.")


# Lecturer menu
def lecturer_menu():
    lecturer_id = validate_lecturer_id_in_file()
    if not lecturer_id:
        return #Exit if invalid Lecturer ID
        
    while True: 
        print("\nLecturer Menu")
        print("1. View Assigned Modules")
        print("2. Record Grades")
        print("3. Track Attendance")
        print("4. View Student Grades")
        print("5. View Student List")
        if lecturer_id == "L101":
            print("6. Add Module (Head of School Only)")  # L101 only sees this
        print("0. Exit")

        choice = input("Enter your choice (press 0 to exit): ").strip()
        if choice == "1":
            view_assigned_modules(lecturer_id)
        elif choice == "2":
            record_grades(lecturer_id)
        elif choice == "3":
            track_attendance(lecturer_id)
        elif choice == "4":
            view_student_grades(lecturer_id)
        elif choice == "5":
            view_student_list(lecturer_id)
        elif choice == "6" and lecturer_id == "L101":
            add_module(lecturer_id)
        elif choice == "0":
            print("Exiting Lecturer Menu.")
            break
        else:
            print("Invalid choice. Please select a valid option.")

