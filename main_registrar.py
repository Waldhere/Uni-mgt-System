def load_data(file_name): #used to load data of a certain files
    with open(file_name, 'r') as file:
        data = [line.strip() for line in file.readlines()]
    return data

def save_data(file_name, data): #used to save data into certain files
    with open(file_name, 'w') as file:
        file.write("\n".join(data))

def register_student(): #registering a student
    """Register a new student."""
    students = load_data('students.txt')
    courses = load_data('courses.txt') #data is saved into the students.txt file and the course.txt file
    student_ids = {line.split(',')[0] for line in students}
    valid_courses = {line.split(',')[0] for line in courses}

    student_id = input("Enter Student ID (SXXX format): ").strip()
    if not student_id.startswith('S') or not student_id[1:].isdigit() or student_id in student_ids: #to make sure that ID is consistent
        print("Invalid or duplicate Student ID. Use a unique ID in SXXX format.")
        return

    name = input("Enter Student Name: ").strip()
    course = input("Enter Course ID: ").strip() #data here will only be updated into the courses.txt file
    if course not in valid_courses:
        print("Invalid Course ID. Please select a valid course from courses.txt.")
        return

    email = f"{student_id}@gmail.com" #when student is registered, gmail account is automatically made and saved
    students.append(f"{student_id},{name},{email},{course}\n") 
    save_data('students.txt', students)
    print("Student registered successfully!")

def update_student(): #to update a student's information such as name
    students = load_data('students.txt')

    student_id = input("Enter Student ID to update: ").strip()
    updated = False

    for i in range(len(students)):
        if students[i].split(',')[0] == student_id:
            name = input("Enter New Name (leave blank to keep current): ").strip()

            details = students[i].split(',')
            if name:
                details[1] = name
            students[i] = ','.join(details) #replaces the old name wih new name
            updated = True
            break

    if updated:
        if not students[-1].endswith('\n'): #Make sure the last student record ends with a new line
            students[-1] += '\n'
        save_data('students.txt', students) #saves data into students.txt file
        print("Student record updated successfully!")
    else:
        print("Student ID not found.")

def manage_enrollments():
    #Manage module enrollments for a student
    enrollments = load_data('enrollments.txt')
    students = load_data('students.txt')
    modules = load_data('modules.txt')

    # Extract module IDs from modules.txt
    valid_modules = {line.split(',')[0] for line in modules}

    student_id = input("Enter Student ID: ").strip()

    # Check if student ID exists in the students.txt file
    student_ids = {line.split(',')[0] for line in students}
    if student_id not in student_ids:
        print("Student ID not found. Please register the student first.")
        return

    # Check if student is already enrolled
    enrollment = next((e for e in enrollments if e.startswith(student_id)), None)
    if enrollment:
        enrolled_modules = enrollment.split(',')[1].split(';')
    else:
        enrolled_modules = []

    # Ask the user whether they want to add or remove modules
    action = input("Do you want to (A)dd or (R)emove modules? (Enter A or R): ").strip().upper()

    if action == 'A':
        # Input the module codes to add
        modules_input = input("Enter Module Codes to add (separated by semicolons): ").strip()
        module_codes_to_add = modules_input.split(';')

        # Validate modules
        invalid_modules = [code for code in module_codes_to_add if code not in valid_modules]
        if invalid_modules:
            print(f"Invalid Module Codes: {', '.join(invalid_modules)}. Please enter codes from the Module list")
            return

        # Add new modules if they are not already in the list
        for code in module_codes_to_add:
            if code not in enrolled_modules:
                enrolled_modules.append(code)

    elif action == 'R':
        # Input the module codes to remove
        modules_input = input("Enter Module Codes to remove (separated by semicolons): ").strip()
        module_codes_to_remove = modules_input.split(';')

        # Validate modules
        invalid_modules = [code for code in module_codes_to_remove if code not in valid_modules or code not in enrolled_modules]
        if invalid_modules:
            print(f"Invalid or Not Enrolled Module Codes: {', '.join(invalid_modules)}.")
            return

        # Remove modules
        for code in module_codes_to_remove:
            if code in enrolled_modules:
                enrolled_modules.remove(code)

    else:
        print("Invalid choice. Please enter either A or R.")
        return

    # Save the updated enrollment data
    if enrollment:
        # Update the existing entry
        enrollments = [f"{student_id},{';'.join(enrolled_modules)}" if e.startswith(student_id) else e for e in enrollments]
    else:
        # Add a new entry if not already in the file
        enrollments.append(f"{student_id},{';'.join(enrolled_modules)}")

    # Save the updated enrollments data
    save_data('enrollments.txt', enrollments)
    print("Enrollments updated successfully!")

def issue_transcript():
    try:
        students = load_data('students.txt')
        enrollments = load_data('enrollments.txt')
        modules = load_data('modules.txt')
        courses = load_data('courses.txt')
        grades = load_data('grades.txt')

        while True:
            student_id = input("Enter Student ID: ").strip()

            # Find the student
            student = next((s for s in students if s.split(',')[0] == student_id), None)
            if student:
                break  # Valid student ID found, exit the loop
            else:
                print("Student ID not found. Please enter a valid Student ID.")

        student_parts = student.split(',')
        if len(student_parts) < 4:
            print("Student data is incomplete.")
            return

        # Parse enrollment details for the student
        enrollment = next((e for e in enrollments if e.startswith(student_id)), None)
        enrolled_modules = enrollment.split(',')[1].split(';') if enrollment and ',' in enrollment else []

        # Parse modules
        module_details = {m.split(',')[0]: m.split(',')[1] for m in modules if ',' in m}

        # Parse grades into a dictionary
        grades_dict = {}
        for line in grades:
            parts = line.split(',')
            if parts[0] == student_id:
                for i in range(1, len(parts), 2):
                    if i + 1 < len(parts):
                        module_id = parts[i]
                        grade = parts[i + 1]
                        grades_dict[module_id] = grade

        # Parse course details
        course_details = {c.split(',')[0]: c.split(',')[1] for c in courses if ',' in c}

        # Display the transcript
        print("\n--- Transcript ---")
        print(f"Student ID: {student_id}")
        print(f"Name: {student_parts[1]}")
        print(f"Course: {course_details.get(student_parts[3], 'N/A')}")
        print("Modules Enrolled:")

        for module in enrolled_modules:
            module_name = module_details.get(module, 'Unknown Module')
            grade = grades_dict.get(module, 'N/A')
            print(f"  {module}: {module_name} | Grade: {grade}")

        print("--- End of Transcript ---\n")

    except Exception as e:
        print(f"An error occurred: {e}")


def view_student_info(): #to view student information
    students = load_data('students.txt')
    student_id = input("Enter Student ID: ").strip()
    student = next((s for s in students if s.split(',')[0] == student_id), None)
    if student:
        details = student.split(',')
        print("\n--- Student Information ---")
        print(f"Student ID: {details[0]}")
        print(f"Name: {details[1]}")
        print(f"Email: {details[2]}")
        print(f"Course: {details[3]}")
        print("--- End of Information ---\n")
    else:
        print("Student ID not found.")

def view_modules(): #to view the modules available
    try:
        with open('modules.txt', 'r') as file:
            modules = file.readlines()
            if modules:
                print("\n--- Modules ---")
                for module in modules:
                    print(module.strip())
            else:
                print("No modules found")
    except FileNotFoundError:
        print("File not found") #used incase there were no modules present in the modules.txt file

def view_courses(): #to view courses available
    try:
        with open('courses.txt', 'r') as file:
            courses = file.readlines()
            if courses:
                print("\n--- Courses ---")
                for course in courses:
                    print(course.strip())
            else:
                print("No Courses found")
    except FileNotFoundError:
        print("File not found") #used incase if no courses were present in the courses.txt file

def view_enrollments(): #to view student's enrollment
    try:
        with open('enrollments.txt', 'r') as file:
            enrollments = file.readlines()
            if enrollments:
                print("\n--- Enrollments ---")
                for enrollment in enrollments:
                    print(enrollment.strip())
            else:
                print("No enrollments found")
    except FileNotFoundError:
        print("File not found") #used incase no students have enrolled yet

def registrar_menu(): #the menu
    while True:
        print("\n--- Student Management System ---")
        print("1. Register New Student")
        print("2. Update Student Records")
        print("3. Manage Enrollments")
        print("4. Issue Transcript")
        print("5. View Student Information")
        print("6. View Modules")
        print("7. View Courses")
        print("8. View Enrollments")
        print("9. Exit")
        choice = input("Enter your choice: ").strip()

        if choice == '1':
            register_student()
        elif choice == '2':
            update_student()
        elif choice == '3':
            manage_enrollments()
        elif choice == '4':
            issue_transcript()
        elif choice == '5':
            view_student_info()
        elif choice == '6':
            view_modules()
        elif choice == '7':
            view_courses()
        elif choice == '8':
            view_enrollments()
        elif choice == '9':
            print("Exiting program. Goodbye!")
            break
        else:
            print("Invalid choice. Please try again.") #if user enters an invalid number or character
