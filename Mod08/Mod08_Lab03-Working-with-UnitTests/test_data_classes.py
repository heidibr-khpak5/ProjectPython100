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

    def test_person_init(self): # test the constructor
        person = Person("John", "Doe")
        self.assertEqual(person.first_name,"John")
        self.assertEqual(person.last_name, "Doe")

    def test_person_invalid_name(self):
        with self.assertRaises(ValueError) as cm:
            person = Person("123", "Doe")
        print(cm.exception)
        with self.assertRaises(ValueError):
            person = Person("John", "123")

    def test_person_str(self):# test the __str__()magic method
        person = Person("John", "doe")
        self.assertEqual(str(person),"John,Doe")



from data_classes_morevalidation import Student
class TestStudent(unittest.TestCase):

    def test_student_init(self):  # test the constructor
        student = Student("John", "Doe",3.8)
        self.assertEqual(student.first_name, "John")
        self.assertEqual(student.last_name, "Doe")
        self.assertEqual(student.gpa,3.8)
        print(student)

    def test_student_invalid_gpa_txt(self):
        with self.assertRaises(ValueError) as cm:
            student=Student("John", "Doe", "Help")
        print(cm.exception)


    def test_student_invalid_gpa_too_high(self):
        with self.assertRaises(ValueError) as cm:
            student=Student("John","Doe",5)
        print(cm.exception)

    def test_student_invalid_gpa_too_low(self):
        with self.assertRaises(ValueError) as cm:
            student = Student("John", "Doe",-3)
        print(cm.exception)

    def test_student_str(self):  # test the __str__()magic method
        student = Student("John", "doe",3.4)
        self.assertEqual(str(student), "John,Doe,3.4")

if __name__==("__main__"): #varifies that the script was running as the mai'main' module
    unittest.main()



