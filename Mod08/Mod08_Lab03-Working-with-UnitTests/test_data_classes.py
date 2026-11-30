# ------------------------------------------------------------------------------------- #
# Title: Test Data Classes Module
# # Description: A collection tests for the data_classes module
# ChangeLog: (Who, When, What)
#   HBreslauer, 2026/11/29 copied this, battled PyCharm and got this running
# -------------------------------------------------------------------------------------- #
#
import unittest
from data_classes import Person

class TestPerson(unittest.TestCase):

    def test_personl_init(self): # test the constructor
        person = Person("John", "Doe")
        self.assertEqual(person.first_name,"John")
        self.assertEqual(person.last_name, "Doe")

    def test_person_invalid_name(self):
        with self.assertRaises(ValueError):
            person = Person("123", "Doe")
        with self.assertRaises(ValueError):
            person = Person("John", "123")

    def test_person_str(self):# test the __str__()magic method
        person = Person("John", "doe")
        self.assertEqual(str(person),"John,Doe")

