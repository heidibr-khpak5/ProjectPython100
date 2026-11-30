# ------------------------------------------------- #
# Title: Lab01 - Working with modules
# # Description: Demonstrates how to use code modules
# ChangeLog: (Who, When, What)
# RRoot,1.1.2030,Created Script
# <Your Name Here>,<Current Date>,Moved classes into a module
# HBreslauer, Nov 29, 2026 took all classes out to application_classes.py
#    included module alias
# ------------------------------------------------- #

import data_classes as data
import processing_classes as proc
import presentation_classes as pres


# Beginning of the main body of this script
students = proc.FileProcessor.read_data_from_file(file_name=data.FILE_NAME,
                                                  student_data=data.students)

# Repeat the following tasks
while True:
    pres.IO.output_menu(menu=data.MENU)

    menu_choice = pres.IO.input_menu_choice()

    if menu_choice == "1":  # Display current data
        pres.IO.output_letter_by_gpa(student_data=data.students)
        continue

    elif menu_choice == "2":  # Get new data (and display the change)
        students = pres.IO.input_student_data(student_data=data.students)
        pres.IO.output_letter_by_gpa(student_data=data.students)
        continue

    elif menu_choice == "3":  # Save data in a file
        proc.FileProcessor.write_data_to_file(file_name=data.FILE_NAME,
                                              student_data=data.students)
        continue

    elif menu_choice == "4":  # End the program
        break  # out of the while loop
