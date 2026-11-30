# ------------------------------------------------- #
# Title: Lab01 - Working with modules
# # Description: Demonstrates how to use code modules
# ChangeLog: (Who, When, What)
# RRoot,1.1.2030,Created Script
# <Your Name Here>,<Current Date>,Moved classes into a module
# HBreslauer, Nov 29, 2026 took all classes out to application_classes.py
#    included module alias
# ------------------------------------------------- #

# TODO 1: Remove the json import statement from this code file

import applications_classes as appcl

# TODO 2: Add an import statement to access the application_class.py code file


# Data -------------------------------------------- #
FILE_NAME: str = 'MyLabData.json'
MENU: str = '''
---- Student GPAs ------------------------------
  Select from the following menu:
    1. Show current student data.
    2. Enter new student data.
    3. Save data to a file.
    4. Exit the program.
--------------------------------------------------
'''

students: list = []  # a table of student data
menu_choice = ''


# TODO 3: Cut and Paste the Person class into the application_class.py code file

# TODO 5: Cut and Paste the FileProcessor class into the application_class.py code file

# TODO 6: Cut and Paste the IO class into the application_class.py code file
# Presentation --------------------------------------- #


# TODO 7: Modify the main body of the script to use the application_classes module
# Beginning of the main body of this script
students = appcl.FileProcessor.read_data_from_file(file_name=FILE_NAME, student_data=students)

# Repeat the following tasks
while True:
    appcl.IO.output_menu(menu=MENU)

    menu_choice = appcl.IO.input_menu_choice()

    if menu_choice == "1":  # Display current data
        appcl.IO.output_letter_by_gpa(student_data=students)
        continue

    elif menu_choice == "2":  # Get new data (and display the change)
        students = appcl.IO.input_student_data(student_data=students)
        appcl.IO.output_letter_by_gpa(student_data=students)
        continue

    elif menu_choice == "3":  # Save data in a file
        appcl.FileProcessor.write_data_to_file(file_name=FILE_NAME, student_data=students)
        continue

    elif menu_choice == "4":  # End the program
        break  # out of the while loop
