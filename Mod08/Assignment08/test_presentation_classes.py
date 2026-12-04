# ------------------------------------------------- #
# Title: Assignment 8 Unit test module presentation.py
# Description: A collection of tests for the presentation classes module
# ChangeLog: (Who, When, What)
# RRoot,1.5.2030,Created Script
# HeidiBreslauer, 2026-12-2, Created and imported stuff
# HeidiBreslauer, 2026-12-2,
# HeidiBreslauer, 2026-12-2,
#
#
# ------------------------------------------------- #

import os
print("CWD is ",os.getcwd())

import unittest
from unittest.mock import patch
from presentation_classes import IO
import data_classes as d_cl

class TestIO(unittest.TestCase):
    def setUp(self):
        self.employee_data = []

    def test_input_menu_choice(self):
        # Simulate user input '2' and check if the function returns '2'
        with patch('builtins.input', return_value='2'):
            choice = IO.input_menu_choice()
            self.assertEqual(choice, '2')

    def test_input_employee_data(self):
        # Simulate user input for employee data
        with patch('builtins.input', side_effect=['John', 'Doe', '2024-10-01',3]):
            IO.input_employee_data(self.employee_data,d_cl.Employee)
            self.assertEqual(len(self.employee_data),1)
            self.assertEqual(self.employee_data[0].first_name, 'John')
            self.assertEqual(self.employee_data[0].last_name, 'Doe')
            self.assertEqual(self.employee_data[0].review_date, '2024-10-01')
            self.assertEqual(self.employee_data[0].review_rating, 3)

        # Simulate invalid GPA input (not a float)
        with patch('builtins.input', side_effect=['Alice', 'Smith', 'invalid']):
            IO.input_employee_data(self.employee_data,d_cl.Employee)
            self.assertEqual(len(self.employee_data), 1)  # Data should not be added due to invalid input

if __name__ == "__main02__":
    unittest.main02()
