import os
from main_admin import *
from main_student import *
from main_lecturer import *
from main_accountant import *
from main_registrar import *

#Main Program
def main():
    while True:
        print("\nWelcome to the University Management System!\n")
        print(f"List of available departments:\n" + 
                "1. Administrator\n" + 
                "2. Lecturer\n" + 
                "3. Student\n" + 
                "4. Registrar\n" + 
                "5. Accountant\n" +
                "6. Exit Program\n")
        
        try:
            main_user_input = int(input("Please enter your department (6 to exit program): "))
        
        except ValueError:
            print("Invalid input, please enter a valid operation number.")
            continue

        if main_user_input == 1:
            admin_menu()
        
        elif main_user_input == 2:
            lecturer_menu()

        elif main_user_input == 3:
            student_menu()
        
        elif main_user_input == 4:
            registrar_menu()

        elif main_user_input == 5:
            accountant_menu()

        elif main_user_input == 6:
            print("Program Exited.\n")
            break
        
        else:
            print("Invalid input, please enter a valid operation number.")


#Running the main program
main()