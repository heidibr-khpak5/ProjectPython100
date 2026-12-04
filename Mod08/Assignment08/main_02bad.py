# ------------------------------------------------------------------------------------------------- #
# Title: Assignment08
# # Description: A collection of classes for managing the application
# ChangeLog: (Who, When, What)
# RRoot,1.5.2030,Created Script
# HeidiBreslauer, 2026-11-30, started moving classes out
# HeidiBreslauer, 2026-12-01, finished moving classes, now need to check all details.
# HeidiBreslauer, 2026-12-01, renamed the file from Assignment08... to main.py Got it all working
# HeidiBreslauer, 2026-12-02, testing the datetime part for unittesting.
#
#
# ------------------------------------------------------------------------------------------------- #


import data_classes as d_cl
import processing_classes as proc_cl
import presentation_classes as pres_cl

employees: list = []  # a table of employee data
menu_choice = ''





# Beginning of the main body of this script
employees = proc_cl.FileProcessor.read_employee_data_from_file(
                file_name=proc_cl.FILE_NAME,
                employee_data=employees),
                employee_type=d_cl.Employee)  # Note this is the class name (ignore the warning)

# Repeat the following tasks
while True:
    pres_cl.IO.output_menu(menu=pres_cl.menu)

    menu_choice = pres_cl.IO.input_menu_choice()

    if menu_choice == "1":  # Display current data
        try:
            pres_cl.IO.output_employee_data(employee_data=employees)
        except Exception as e:
            pres_cl.IO.output_error_messages(e)
        continue

    elif menu_choice == "2":  # Get new data (and display the change)
        try:
            employees = pres_cl.IO.input_employee_data(employee_data=employees,
                                                       employee_type=d_cl.Employee)  # Note this is the class name (ignore the warning)
            pres_cl.IO.output_employee_data(employee_data=employees)
        except Exception as e:
            pres_cl.output_error_messages(e)
        continue

    elif menu_choice == "3":  # Save data in a file1
        try:
            proc_cl.FileProcessor.write_employee_data_to_file(
                            file_name=proc_cl.FILE_NAME, employee_data=employees)
            print(f"Data was saved to the {proc_cl.FILE_NAME} file.")
        except Exception as e:
            pres_cl.output_error_messages(e)
        continue

    elif menu_choice == "4":  # End the program
        print("Good Bye.")
        break  # out of the while loop
