import datetime

# Why use lots of functions in the first place?
# To make the program simpler, affective and more efficient. Such as def, having to use block of codes just by calling in anywhere in the program is efficient and time saving.
# This function is used for managing and recording tuition fees for students.
def add_check_tuition():  # Record tuition fees paid by students.
    try:  # Testing a block of code for errors, except block lets you handle the error (specified error or all error). Why? To make sure the inputted value is correct.
        with open("students.txt", "r") as file:
            lines = file.readlines()  # To read students.txt.

        try:
            with open("Student_Payment.txt", "r") as second_file:
                sec_lines = second_file.readlines()  # To read Student_Payment.txt. Separated with reading students.txt because they serve different purposes and handles different types of data.
        except FileNotFoundError:
            sec_lines = []

        check_existing_id = set()  # Used to store only unique IDs from sec_lines.
        for line in sec_lines:
            if line.strip():
                student_id = line.split(",")[0].strip()  # The [0] here is used to read the first column which is the student ID. WHy? because we need the student ID for the set (critical).
                check_existing_id.add(student_id)  # .add is for adding the extracted student_id to check_existing_id for the set, set ensures that the unique ID has no duplicate.

        print("\nEnter student ID to check or add (Sxxx)")
        while True:
            stu_id = input("> ").strip()  # To clean it of any trace of white space.
            if not stu_id:  # If the user entered nothing.
                print("Entered input cannot be empty.")
            else:
                break

        student_found = False  # Setting the values first for easy update later on.
        student_name = None
        for line in lines:
            if line.strip():
                student_id, student_name_temp, *_ = line.split(",")
                student_id = student_id.strip()
                student_name_temp = student_name_temp.strip()

                if student_id == stu_id:
                    student_found = True
                    student_name = student_name_temp  # If ID is correct, it will add the name too alongside the ID.
                    break

        if not student_found:
            print(f"\nStudent {stu_id} is not found in students.txt, please double check ID and format.")
            return

        if stu_id in check_existing_id:
            print(f"\n{stu_id} is already stored.")
            return

        max_paid_fee = 36000
        monthly_fee = 1000
        max_paid_month = 36
        while True:  # Loops until inputted value is correct. Makes it user-friendly.
            try:
                print("Enter amount for payment (whole numbers without decimal)")
                paid_fee = int(input("> "))
                if paid_fee < 0:  # Make sure inputted fee is not negative.
                    print("Please enter a valid payment amount.")
                    continue  # If the condition is met, it will skip the rest of the code.
                elif paid_fee > max_paid_fee:  # Make sure inputted fee is not more than RM36000.
                    print("Please enter amount of payment less than or equal to RM36000.")
                    continue
                break  # Break out of the loop when the condition is met (correct value).
            except ValueError:  # If the user inputs alphabets/words (string), it will print a message/error. Why? To make sure the inputted value is correct.
                print("Invalid input. Please enter a valid number of months.")

        paid_month = paid_fee // monthly_fee
        unpaid_month = max_paid_month - paid_month  # Unpaid month/s is the max 36 months subtracted by paid month/s.
        unpaid_fee = unpaid_month * monthly_fee  # Same concept as paid fee.
        if paid_month == max_paid_month:  # To make sure the status changes when the students fully paid all 36 months.
            status = "Fully Paid"
        else:  # If not fully paid the satus of "Not Fully Paid" will remain the same.
            status = "Not Fully Paid"

        with open("Student_Payment.txt", "a") as second_file:
            new_student = f"\n{stu_id},{student_name},{unpaid_month},{unpaid_fee},{paid_month},{paid_fee},{status}"
            second_file.write(new_student)

        if paid_fee == 0:  # Used to only store the student when no payment has been made.
            print(f"Student {student_name} successfully stored.")

        else:
            with open("Payment_records.txt", "a") as new_file:  # To store the values/data in a new file.
                current_time = datetime.datetime.now()
                receipt_line = f"Student ID: {stu_id}, Student Name: {student_name}, Paid Fee: RM{paid_fee}, Date And Time: {current_time}"
                new_file.write(receipt_line + "\n")  # To write the receipt in the file with the template above.

            print(f"Student {student_name} successfully stored and generated the receipt.")

    except FileNotFoundError:  # To give an error when the related file is not found and to not shut the program because of the error.
        print("The file does not exist.")


# Function displays the list of students with outstanding fees (not fully paid).
def outstanding_fees():  # View Outstanding Fees.
    try:
        print("\n--- All Outstanding Fees Data ---")
        with open("Student_Payment.txt", "r") as file:
            fees = file.readlines()

            if fees:
                for line in fees:
                    line = line.strip()  # .strip() is used to remove any leading and trailing whitespace (makes it cleaner and easy to read).
                    if len(line.split(",")) != 7:  # Check if the columns are not 7. Used as a failsafe for the program if txt format is wrong.
                        print(f"Invalid data format in Student_Payment.txt: {line}")
                        continue
                    student_id, student_name, unpaid_month, unpaid_fee, paid_month, paid_fee, status = line.split(",")
                    unpaid_month = int(unpaid_month)  # Changing the string inside the txt files to integer for the program to read.
                    unpaid_fee = int(unpaid_fee)
                    if unpaid_fee != 0 and unpaid_month != 0:  # To remove those that have fully paid.
                        print(f"Student ID: {student_id}, Student Name: {student_name}, Unpaid month/s: {unpaid_month}, Unpaid fees: RM{unpaid_fee}")  # A template to be printed.
            else:
                print("No fees detected.")

    except FileNotFoundError:
        print("Corresponding file does not exist.")


# This function allows the user to update the payment records for a specific student.
def payment_records():  # Update Payment Records.
    print("\n--- Update Existing Payment Records ---")
    try:
        with open("Student_Payment.txt", "r") as file:
            lines = file.readlines()

        print("Enter student ID to update (Sxxx)")
        while True:
            stu_id = input("> ").strip()  # To clean it of any trace of white space.
            if not stu_id:  # If the user entered nothing.
                print("Entered input cannot be empty.")
            else:
                break

        print(f"Enter the payment amount made by {stu_id} (Please enter whole numbers without decimal)")
        while True:
            try:
                while True:
                    payment = int(input("> "))
                    if not payment:
                        print("Entered input cannot be empty.")
                    else:
                        break
                if payment < 0:  # To make sure the inputted payment is not negative.
                    print(f"\nPlease enter positive amount of fees to update the record.")
                    continue
                elif payment == 0:  # To make sure the inputted payment is not 0.
                    print("Please do not enter 0 for payment.")
                    continue
                break
            except ValueError:
                print("Please enter the instructed values.")

        updated = False  # Track whether a student's payment record has been successfully updated or not.
        updated_lines = []  # Initialize an empty list where the data will be stored. Why? To temporary store them before writing them in the file.
        receipt_lines = []

        # Update for both txt files.
        for line in lines:
            line = line.strip()
            if not line or len(line.split(",")) != 7:  # Skips invalid or empty lines and check format. To ensure correct format before updating.
                continue
            if len(line.split(",")) != 7:
                print(f"Invalid data format in Student_Payment.txt: {line}")
                continue
            student_id, student_name, unpaid_month, unpaid_fee, paid_month, paid_fee, status = line.split(",")
            paid_fee = int(paid_fee)

            max_paid_fee = 36000
            monthly_fee = 1000
            if stu_id == student_id:  # To check if the name in the text file is the same as the inputted name.
                if paid_fee + payment > max_paid_fee:  # If the student overpaid, it will give an error.
                    print("The student has overpaid more than the required RM36000.")
                    return
                paid_fee += payment

                new_paid_fee = paid_fee  # Set new variable, the total added amount.
                new_paid_month = paid_fee // monthly_fee
                new_unpaid_fee = max_paid_fee - paid_fee
                new_unpaid_month = new_unpaid_fee // monthly_fee
                new_status = "Fully Paid" if paid_fee == max_paid_fee else "Not Fully Paid"  # If payment is 36000, then status will be "Fully Paid".

                current_time = datetime.datetime.now()
                updated_lines.append(f"{student_id},{student_name},{new_unpaid_month},{new_unpaid_fee},{new_paid_month},{new_paid_fee},{new_status}")  # .append is for keeping the existing data and add a new one after it.
                receipt_lines.append(f"Student ID: {student_id}, Student Name: {student_name}, Paid Fee: RM{payment}, Date And Time: {current_time}\n")  # The format of which the string will be written in the new file.
                updated = True  # If updated correctly True, if no then False.
            else:
                updated_lines.append(line)  # Does not change the existing data if failed in any way.

        if updated:  # If successfully updated, it will continue.
            # Write updated to txt file.
            with open("Student_Payment.txt", "w") as file:
                file.write("\n".join(updated_lines) + "\n")  # Join is used to gather all strings automatically rather than manually (line by line).
            print(f"\nPayment successfully updated for {stu_id}")

            with open("Payment_records.txt", "a") as new_file:
                for line in receipt_lines:  # This time trying the manual line per line way.
                    new_file.write(line)  # To write the receipt in the file with the template above.
            print("Fee receipts have also been generated and saved in Payment_records.txt.")
        if not updated:
            print(f"Student ID {stu_id} not found in the payment records, please double check ID.")
            return

    except FileNotFoundError:
        print("The file does not exist.")
    except ValueError:
        print("Invalid input. Please make sure you entered the correct name and the amount of paid fee.")


# This function generates fee receipts to Fee_Receipts.txt file for students based on the data in Issue_fee.txt file.
def issue_fee_receipts():
    print("\n--- Student Issue Fee Receipt Generator ---")
    try:
        with open("Payment_records.txt", "r") as file:
            lines = file.readlines()
        print("Enter student ID to proceed (Sxxx)")
        while True:
            stu_id = input("> ").strip()  # To clean it of any trace of white space.
            if not stu_id:  # If the user entered nothing.
                print("Entered input cannot be empty.")
            else:
                break

        student_found = False  # Set false for updating to true later on. Used to help the flow and keep track if updated or not.
        for line in lines:
            line = line.strip()
            if not line:  # Used to skip empty lines without value. Ensures it skips it with continue (skips the code after it and loops back).
                continue

            # All fo these are used to get the data from the txt file in full detail, by stating where to start, strip it and extract.
            parts = line.split(",")
            student_id = parts[0].split(":")[1].strip()
            student_name = parts[1].split(":")[1].strip()
            paid_fee = parts[2].split(":")[1].strip()
            date_and_time = ":".join(parts[3].split(":")[1:]).strip()

            if stu_id == student_id:
                student_found = True
                receipt = f"\nStudent ID: {student_id}, Student Name: {student_name}, Paid Fee: {paid_fee}, Date And Time: {date_and_time}"  # The format of which the string will be written in the new file.
                print(receipt)

        if not student_found:
            print(f"{stu_id} has no payment history, please double check ID.")
    except FileNotFoundError:
        print("The file does not exist.")


# This function displays a summary of the total fees paid versus the outstanding fees for each student.
def financial_summary():
    while True:
        try:
            print("\n--- Financial Summary ---")
            print("1. View Individual Summary.")
            print("2. View All Summary List.")
            print("3. Go Back To Main Menu.")
            print(f"\nEnter choice (1-3)")
            choice = int(input("> "))
            if choice == 1:
                try:
                    with open("Student_Payment.txt", "r") as file:
                        lines = file.readlines()
                    print("Enter student ID to view individual summary (Sxxx)")
                    while True:
                        stu_id = input("> ").strip()  # To clean it of any trace of white space.
                        if not stu_id:  # If the user entered nothing.
                            print("Entered input cannot be empty.")
                        else:
                            break
                    student_found = False

                    for line in lines:
                        line = line.strip()
                        if not line:
                            continue
                        if len(line.split(",")) != 7:
                            print(f"Invalid data format in Student_Payment.txt: {line}")
                            continue
                        student_id, student_name, unpaid_month, unpaid_fee, paid_month, paid_fee, status = line.split(",")
                        if stu_id == student_id:
                            unpaid_month = int(unpaid_month)
                            unpaid_fee = int(unpaid_fee)
                            paid_month = int(paid_month)
                            paid_fee = int(paid_fee)
                            receipt = f"Student ID: {student_id}, Student Name: {student_name}, Unpaid Month: {unpaid_month}, Unpaid Fee: RM{unpaid_fee}, Paid Month: {paid_month}, Paid Fee: RM{paid_fee}, Status: {status}"
                            print(f"{stu_id}:")
                            print(receipt)
                            student_found = True
                            break

                    if not student_found:
                        print(f"{stu_id} is not found, please double check ID.")
                except ValueError:
                    print("Value error found in data .txt file, please modify the data.")
                except FileNotFoundError:
                    print("The file does not exist.")

            elif choice == 2:
                try:
                    with open("Student_Payment.txt", "r") as file:  # For reading the main txt file.
                        lines = file.readlines()

                    print("All Students Financial Summary:")
                    for line in lines:
                        line = line.strip()
                        if line:
                            if len(line.split(",")) != 7:
                                print(f"Invalid data format in Student_Payment.txt: {line}")
                                continue
                            student_id, student_name, unpaid_month, unpaid_fee, paid_month, paid_fee, status = line.split(",")  # Separates the string into parts when comma is there.
                            unpaid_month = int(unpaid_month)
                            unpaid_fee = int(unpaid_fee)
                            paid_month = int(paid_month)
                            paid_fee = int(paid_fee)
                            print(f"Student ID: {student_id}, Student Name: {student_name}, Unpaid Month: {unpaid_month}, Unpaid Fee: RM{unpaid_fee}, Paid Month: {paid_month}, Paid Fee: RM{paid_fee}, Status: {status}")  # Printing the values inside the file.

                except FileNotFoundError:
                    print("The file does not exist.")
                except ValueError:
                    print("Value error found in data .txt file, please modify the data.")

            elif choice == 3:
                print("Exiting financial summary...")
                break

            else:
                print("Please enter the number 1-3.")
        except ValueError:
            print("Please enter the integer 1-3.")


# This is the entry point of the program, it presents a menu option for the user.
def accountant_menu():
    print("=" * 44)
    print("       Welcome To Accountant Program!")
    print("=" * 44)

    while True:  # Makes a loop until the inputted value is correct (1-6).
        try:
            print("\nMain Menu")  # Prompt the user for choices.
            print("-" * 44)
            print("1. Check Or Add Student Record.")
            print("2. View List Of All Outstanding Fees.")
            print("3. Update Existing Payment Record.")
            print("4. Generate And Save Student Issue Fee Receipt.")
            print("5. View List Of All Financial Summary.")
            print("6. Exit.")
            print("-" * 44)

            print("Enter choice (1-6)")
            choice = int(input("> "))
            print("=" * 44)

            # Depending on the choices, it will run a specific function from def above.
            if choice == 1:
                add_check_tuition()  # To call add_check_tuition function.
            elif choice == 2:
                outstanding_fees()  # To call outstanding_fees function.
            elif choice == 3:
                payment_records()  # To call payment_records function.
            elif choice == 4:
                issue_fee_receipts()  # To call issue_fee_receipts function.
            elif choice == 5:
                financial_summary()  # To call financial_summary function.
            elif choice == 6:
                print(f"\nSee you next time.")
                print(f"\nReturning to main menu...")
                break  
            else:  # If the inputted fee is not between 1-6.
                print("Please select a valid option (1-6).")

        except ValueError:  # If the inputted value is a string.
            print("Please enter a valid number.")
