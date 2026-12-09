# ------------------------------------------------------------------------------------- #
# Title:Processing Classes Module
# # Description: A collection of presentation classes input choice, employee data,
#       output menu, output error messages,
# ChangeLog: (Who, When, What)
# HeidiBreslauer, 20261201, Created script
# HeidiBreslauer, 20261203, fighting cwd, pycharm
# HeidiBreslauer, 20261207, more ideas on validating dates
# -------------------------------------------------------------------------------------- #

menu:str = '''
---- Employee Ratings ------------------------------
  Select from the following menu:
    1. Show current employee rating data.
    2. Enter new employee rating data.
    3. Save data to a file.
    4. Exit the program.
--------------------------------------------------
'''

menu_choice=""


class IO:
    """
    A collection of presentation layer functions that manage user input and output

    ChangeLog: (Who, When, What)
    RRoot,1.1.2030,Created Class
    """
    pass

    @staticmethod
    def output_error_messages(message: str, error: Exception = None):
        """ This function displays a custom error messages to the user

        ChangeLog: (Who, When, What)
        RRoot,1.3.2030,Created function

        :param message: string with message data to display
        :param error: Exception object with technical message to display

        :return: None
        """

        print(message, end="\n\n")
        if error is not None:
            print("-- Technical Error Message -- ")
            print(error, error.__doc__, type(error), sep='\n')


    @staticmethod
    def output_menu(menu: str):
        """ This function displays the menu of choices to the user

        ChangeLog: (Who, When, What)
        RRoot,1.1.2030,Created function

        :return: None
        """
        print()
        print(menu)
        print()


    @staticmethod
    def input_menu_choice():
        """ This function gets a menu choice from the user

        ChangeLog: (Who, When, What)
        RRoot,1.1.2030,Created function

        :return: string with the users choice
        """
        choice = "0"
        try:
            choice = input("Enter your menu choice number: ")
            if choice not in ("1", "2", "3", "4"):  # Note these are strings
                raise Exception("Please, choose only 1, 2, 3, or 4")
        except Exception as e:
            IO.output_error_messages(e.__str__())  # passing the exception object to avoid the technical message

        return choice


    @staticmethod
    def output_employee_data(employee_data: list):
        """ This function displays employee data to the user

        ChangeLog: (Who, When, What)
        RRoot,1.1.2030,Created function

        :param employee_data: list of employee object data to be displayed

        :return: None
        """
        message:str = ''
        print()
        print("-" * 70)
        for employee in employee_data:
            if employee.review_rating == 5:
                message = " {} {} is rated as 5 (Leading) on {}"
            elif employee.review_rating == 4:
                message = " {} {} is rated as 4 (Strong) on {}"
            elif employee.review_rating == 3:
                message = " {} {} is rated as 3 (Solid) on {}"
            elif employee.review_rating == 2:
                message = " {} {} is rated as 2 (Building) on {}"
            elif employee.review_rating == 1:
                message = " {} {} is rated as 1 (Not Meeting Expectations) on {}"

            print(message.format(employee.first_name, employee.last_name, employee.review_date))
        print("-" * 70)
        print()


    @staticmethod
    def input_employee_data(employee_data: list,employee_type:Employee):
        """ This function gets the first name, last name, and GPA from the user

        ChangeLog: (Who, When, What)
        RRoot,1.1.2030,Created function
        Heidi Breslauer, 20261207: added comment about adding more date validation with
            normalize_date and (%y-%m-%d), strp and more

        :param employee_data: list of dictionary rows to be filled with input data

        :return: list
        """

        try:
            # Input the data
            employee_object = employee_type()
            employee_object.first_name = input("What is the employee's first name? ")
            employee_object.last_name = input("What is the employee's last name? ")
            while True:
                try:  # I want to get the user to input the correct date format instead
                        # of starting over. Need to clean up many error messages from different modules
                    employee_object.review_date = input("What is their review date YYYY-MM-DD? ")
                    break

                except ValueError as e:
                    IO.output_error_messages(
                        "Wrong format. Please enter in yyyy-mm-dd "
                        "found in pres_cl",e)    # HB test to see which message gets printed
                        # Heidi: I wanted to add validation that the date was a real date using
                        # (%y-%m-%d) and normalize_date, but I ran out of time for this version

            employee_object.review_rating = int(input("What is their review rating integer 1,2,3.4.5? "))
            employee_data.append(employee_object)

        except ValueError as e:
            IO.output_error_messages("That value is not the correct type of data!", e)
        except Exception as e:
            IO.output_error_messages("There was a non-specific error!", e)

        return employee_data
