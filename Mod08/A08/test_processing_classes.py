# ------------------------------------------------------------------------------- #
# Title: Test Processing Classes Module
# # Description: A collection of tests for the processing classes module
# ChangeLog: (Who, When, What)
# RRoot,1.5.2030,Created Script
# ------------------------------------------------------------------------------- #

import unittest
import tempfile
import json
import data_classes as d_cl
from processing_classes import FileProcessor


class TestFileProcessor(unittest.TestCase):
    def setUp(self):
        # Create a temporary file for testing
        self.temp_file = tempfile.NamedTemporaryFile(delete=False)
        self.temp_file_name = self.temp_file.name
        self.employee_data = []

    def tearDown(self):
        # Clean up and delete the temporary file
        self.temp_file.close()

    def test_read_data_from_file(self):
        # Create some sample data and write it to the temporary file
        sample_data = [
            {"FirstName": "John", "LastName": "Doe", "ReviewDate": "2021-07-01", "ReviewRating": 3},
            {"FirstName": "Alice", "LastName": "Smith", "ReviewDate": "2022-07-01", "ReviewRating": 4},
        ]
        with open(self.temp_file_name, "w") as file:
            json.dump(sample_data, file)

        # Call the read_data_from_file method and check if it returns the expected data
        FileProcessor.read_employee_data_from_file(self.temp_file_name, self.employee_data,d_cl.Employee)

        # Assert that the employee_data list contains the expected employee objects
        for each, employee in enumerate(self.employee_data):
            #self.assertEqual(len(self.employee_data), len(sample_data))
            self.assertEqual(employee.first_name, sample_data[each]["FirstName"])
            self.assertEqual(employee.last_name, sample_data[each]["LastName"])
            self.assertEqual(employee.review_date,sample_data[each]["ReviewDate"])
            self.assertEqual(employee.review_rating,sample_data[each]["ReviewRating"])

if __name__ == "__main__":
    unittest.main()
