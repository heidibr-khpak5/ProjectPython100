# ------------------------------------------------- #
# Title: Assignment 8 Unit test module data_classes.py
# Description: Test many possibilities in data classes for Employee Rating Data
# ChangeLog: (Who, When, What)
# HeidiBreslauer, 2026-12-2, Created and imported stuff
#
#
# ------------------------------------------------- #
import unittest
import data_classes as d_cl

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
        perrson=person("Aretha", "franklin")
        self.assertEqual(str(person),"Aretha,Franklin")


if __name__==("__main_02__"):
    unittest.main02()



