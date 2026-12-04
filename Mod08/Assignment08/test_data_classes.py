# ------------------------------------------------- #
# Title: Assignment 8 Unit test module data_classes.py
# Description: Test many possibilities in data classes for Employee Rating Data
# ChangeLog: (Who, When, What)
# HeidiBreslauer, 2026-12-2, Created and imported stuff
# HeidiBreslauer, 2026-12-2, created tests for Person class
# HeidiBreslauer, 2026-12-2, created tests for Employee class. stuck on mondule not found
#
#
# ------------------------------------------------- #
import unittest


from data_classes import Person
class TestPerson(unittest.TestCase):

    def test_person_init(self):
        person = Person("Aretha", "Franklin")
        self.assertEqual(person.first_name,"Aretha")
        self.assertEqual(person.last_name,"Franklin")

    def test_person_invalid_name(self):
       with self.assertRaises((ValueError)) as cm:
           person = Person("Aretha Jane","Franklin")
       print(cm.exception)
       with self.assertRaises(ValueError) as cm:
           person = Person("Aretha","Franklin2")
       print(cm.exception)

    def test_person_str(self): #test magic method
        person=Person("Aretha", "franklin")
        self.assertEqual(str(person),"Aretha,Franklin")

from data_classes import Employee
class TestEmployee(unittest.TestCase):

    def test_employee_init(self):
        employee = Employee("Hank", "Williams", "1975-12-24", 4)
        self.assertEqual(employee.first_name,"Hank")
        self.assertEqual(employee.last_name, "Williams")
        self.assertEqual(employee.review_date, "1975-12-24")
        self.assertEqual(employee.review_rating, 4)
        print(employee)

    def test_employee_invalid_review_date_txt(self):
        with self.assertRaises(ValueError) as cm:
            employee = Employee("Hank", "Williams", "12-24-1975", 4)
        print(cm.exception)

    def test_employee_bad_date(self):
        with self.assertRaises(ValueError) as cm:
            employee = Employee("Hank","Williams","1975-12-24", "Real Bad")
            print(cm.exception)

    def test_student_str(self):
        employee = Employee("Hank", "Williams", "1975-12-24", 4)
        self.assertNotEqual(str(employee), "Hank,Williams,1975-12-24,5")


if __name__==("__main_02__"):
    unittest.main02()



