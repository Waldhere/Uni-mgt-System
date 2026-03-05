#Student View

# Function to validate student ID format (e.g., S1XX)
def validate_student_id(student_id):
    if student_id.startswith('S1') and len(student_id) == 4 and student_id[1:].isdigit():
        return True
    else:
        print("Invalid Student ID. Please enter the correct format (S1XX).")
        return False

#Function to get valid student IDs to use for verification
def validate_student_id_in_file():
    valid_ids = set()

    # Load valid student IDs from students.txt
    try:
        with open("students.txt", "r") as file:
            lines = file.readlines()[1:]  # Skip the header
            valid_ids = {line.split(",")[0].strip() for line in lines}

    except FileNotFoundError:
        print("Error: students.txt file not found.")
        return None  # Return None to indicate failure

    except IOError:
        print("Error reading the students.txt file. Please check permissions.")
        return None  # Return None to indicate failure

    # Prompt for a valid student ID
    while True:
        student_id = input("Enter your Student ID (e.g., S1XX): ").strip()
        if student_id in valid_ids:
            return student_id  # Return the valid student ID
        else:
            print("Invalid Student ID. Please enter an ID that exists in the system.")


# Function to validate module ID format (e.g., CSS101)
def validate_module_id(module_id):
    if len(module_id) != 6 or not module_id.isalnum():
        print("Hmm, that module ID doesn't look right. It should be 6 alphanumeric characters long.")
        return False
    return True


# Function to display available modules
def show_available_modules():
    with open("modules.txt", "r") as file:
        #next(file)  # Skip header
        print("\nHere are the available modules you can enroll in:")
        for line in file:
            module = line.strip().split(",")
            print(f"Module ID: {module[0]}, Name: {module[1]}")  # Changed course code to module ID


# Function to enroll in a module
def register_for_module(student_id):
    if not validate_student_id(student_id):
        return  # Exit if invalid student ID

    show_available_modules()  # Show all available modules
    module_id = input("\nPlease enter the Module ID you'd like to enroll in: ").strip().upper()

    if not validate_module_id(module_id):
        return  # Exit if invalid module ID

    # Check if the module ID is valid
    with open("modules.txt", "r") as file:
        is_valid_module = any(line.startswith(module_id) for line in file)

    if not is_valid_module:
        print("Oops, we couldn't find that module. Please double-check the ID and try again.")
        return
    
    #Read the enrollments
    enrollments = {}
    try:
        with open("enrollments.txt", "r") as enroll_file:
            for line in enroll_file:
                student_id_in_file, enrolled_modules = line.strip().split(",", 1)
                enrollments[student_id_in_file] = enrolled_modules.split(";")
    except FileNotFoundError:
        pass  #Proceed with empty dictionary if file does not exist

    # Check if already enrolled
    if student_id in enrollments:
        if module_id in enrollments[student_id]:
            print("It looks like you're already enrolled in that module. No need to enroll again!")
            return
        else:
            # Add the new module to the list of modules
            enrollments[student_id].append(module_id)
    else:
        # If the student is not in the enrollments file, create a new entry
        enrollments[student_id] = [module_id]

    # Add the student's enrollment to the file
    with open("enrollments.txt", "w") as enroll_file:
        for student_id, modules in enrollments.items():
            enroll_file.write(f"{student_id},{';'.join(modules)}\n")

    print(f"\nYay! You've successfully enrolled in the {module_id} module.")


# Function to view student's grades
def check_grades(student_id):
    try:
        with open("grades.txt", "r") as grades_file:
            student_grades = [line.strip().split(",") for line in grades_file if line.startswith(student_id)]

        if not student_grades:
            print("\nLooks like you don't have any grades recorded yet.")
            return

        print("\nHere are your grades:")
        for entry in student_grades:
            module_id, grade = entry[1], entry[2]  # Changed course code to module ID
            print(f"Module ID: {module_id}, Grade: {grade}")  # Changed course code to module ID

    except FileNotFoundError:
        print("\nWe couldn't find your grades file. Please check back later.")


# Function to view attendance and calculate attendance percentage
def view_attendance(student_id):
    try:
        with open("attendance.txt", "r") as attendance_file:
            attendance_records = [line.strip().split(",") for line in attendance_file if line.startswith(student_id)]

        if not attendance_records:
            print("\nWe couldn't find any attendance records for you. Make sure you're enrolled in the modules.")
            return

        total_classes = len(attendance_records)
        present_classes = sum(1 for record in attendance_records if record[2].lower() == "present")

        attendance_percentage = (present_classes / total_classes) * 100

        print("\nHere are your attendance records:")
        for record in attendance_records:
            module_id, attendance_status = record[1], record[2]  # Changed course code to module ID
            print(f"Module ID: {module_id}, Status: {attendance_status}")  # Changed course code to module ID

        print(f"\nOverall Attendance: {attendance_percentage:.2f}%")

    except FileNotFoundError:
        print("\nWe couldn't find your attendance file. Please check with your lecturer.")


# Function to unenroll from a module
def remove_from_module(student_id):
    module_id = input("\nEnter the Module ID you want to unenroll from: ").strip().upper()

    if not validate_module_id(module_id):
        return  # Exit if invalid module ID

    try:
        with open("enrollments.txt", "r") as enroll_file:
            enrollments = enroll_file.readlines()

        updated_enrollments = []  # This will hold the updated records
        student_found = False  # Flag to track if we found the student to update
        module_found = False  # Flag to track if the module is found for the student

        # Iterate through the file and update only the logged-in student
        for line in enrollments:
            student_data = line.strip().split(",", 1)
            if len(student_data) > 1:
                current_student_id = student_data[0]
                enrolled_modules = student_data[1].split(";")  # List of modules the student is enrolled in

                # Only process the current student
                if current_student_id == student_id:  # Check if this is the logged-in student's ID
                    student_found = True

                    # Check if the student is enrolled in the module
                    if module_id in enrolled_modules:
                        enrolled_modules.remove(module_id)  # Remove the module from the list
                        module_found = True  # Set flag to true as the module was found and removed

                        # If the student has no modules left, remove the entire line
                        if not enrolled_modules:
                            continue  # Do not add this student to the updated enrollments (i.e., remove student completely)
                        else:
                            updated_enrollment = f"{student_id},{';'.join(enrolled_modules)}\n"
                            updated_enrollments.append(updated_enrollment)
                    else:
                        updated_enrollments.append(line)  # If module is not found, keep the original record
                else:
                    updated_enrollments.append(line)  # Add unchanged student record

        # Check if the student was found, and if the module was found and removed
        if not student_found:
            print(f"\nStudent with ID {student_id} not found in the enrollment records.")
            return
        if not module_found:
            print(f"\nYou are either not enrolled in the {module_id} module, or that module does not exist. So there's nothing to remove.")
            return

        # Write the updated enrollments back to the file
        with open("enrollments.txt", "w") as enroll_file:
            enroll_file.writelines(updated_enrollments)

        print(f"\nYou've successfully unenrolled from the {module_id} module.")

    except FileNotFoundError:
        print("\nWe couldn't find the enrollments file.")


    

#Student Menu
def student_menu():
    student_id = validate_student_id_in_file()
    if not student_id:
        return  # Exit if invalid student ID
        
    while True:
        print("\nWelcome to the Student Portal! Choose an option to continue:")
        print("1. View Available Modules")
        print("2. Enroll in a Module")
        print("3. Check Your Grades")
        print("4. View Your Attendance")
        print("5. Unenroll from a Module")
        print("6. Back to main menu")
        choice = input("\nEnter the number of your choice: ")

        if choice == '1':
            show_available_modules()
        elif choice == '2':
            register_for_module(student_id)
        elif choice == '3':
            check_grades(student_id)
        elif choice == '4':
            view_attendance(student_id)
        elif choice == '5':
            remove_from_module(student_id)  # Option to unenroll
        elif choice == '6':
            print("Returning to main menu...\n")
            break
        else:
            print("\nOops! That option doesn't exist. Please choose a valid number.")