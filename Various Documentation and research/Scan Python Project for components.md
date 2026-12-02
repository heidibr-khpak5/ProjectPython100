Scan Python Project for components



If you're trying to scan a Python project and produce a summary of each file's:



Classes

Functions/methods

Variables

Return types (if available)

Top-level constants



the best tool is Python's built-in ast module.



A simple approach looks like this:



import ast

import os



def scan\_python\_file(filepath):

&#x20;   with open(filepath, "r", encoding="utf-8") as f:

&#x20;       tree = ast.parse(f.read())



&#x20;   print(f"\\nFILE: {filepath}")



&#x20;   for node in tree.body:



&#x20;       # Classes

&#x20;       if isinstance(node, ast.ClassDef):

&#x20;           print(f"CLASS: {node.name}")



&#x20;       # Top-level functions

&#x20;       elif isinstance(node, ast.FunctionDef):

&#x20;           returns = "Unknown"



&#x20;           if node.returns:

&#x20;               if isinstance(node.returns, ast.Name):

&#x20;                   returns = node.returns.id



&#x20;           print(f"FUNCTION: {node.name} -> {returns}")



&#x20;       # Top-level variables/constants

&#x20;       elif isinstance(node, ast.Assign):

&#x20;           for target in node.targets:

&#x20;               if isinstance(target, ast.Name):

&#x20;                   print(f"VARIABLE: {target.id}")





def scan\_project(root\_folder):

&#x20;   for root, dirs, files in os.walk(root\_folder):

&#x20;       for file in files:

&#x20;           if file.endswith(".py"):

&#x20;               scan\_python\_file(os.path.join(root, file))





scan\_project(".")





Output might look like:



FILE: person.py

CLASS: Person

VARIABLE: VERSION



FILE: student.py

CLASS: Student



FILE: utilities.py

FUNCTION: load\_data -> dict

FUNCTION: save\_data -> bool

VARIABLE: DEFAULT\_PATH



If you want methods inside classes too

if isinstance(node, ast.ClassDef):

&#x20;   print(f"CLASS: {node.name}")



&#x20;   for item in node.body:

&#x20;       if isinstance(item, ast.FunctionDef):

&#x20;           print(f"    METHOD: {item.name}")





Output:



CLASS: Person

&#x20;   METHOD: \_\_init\_\_

&#x20;   METHOD: full\_name



CLASS: Student

&#x20;   METHOD: \_\_init\_\_

&#x20;   METHOD: calculate\_gpa



Return type meaning



You asked:



return (what is this a value, method, ?)



The return type is simply what the function gives back.



Examples:



def get\_name() -> str:

&#x20;   return "John"





returns a str.



def get\_age() -> int:

&#x20;   return 25





returns an int.



def create\_student() -> Student:

&#x20;   return Student("John", "Doe", 3.5)





returns a Student object.



def save\_file() -> bool:

&#x20;   return True





returns a bool.



For a project documentation tool



A really useful report format is:



student.py



Class Student(Person)

&#x20;   \_\_init\_\_(first\_name, last\_name, gpa)

&#x20;   calculate\_gpa()



Variables

&#x20;   MAX\_GPA

&#x20;   MIN\_GPA



\-------------------------------------------------



json\_helper.py



Functions

&#x20;   load\_json(filename) -> dict

&#x20;   save\_json(filename, data) -> bool



Variables

&#x20;   DEFAULT\_FILE





This gives you a quick "table of contents" for the entire project.



As you get further into Python, learning the ast module is worth it. It's the same mechanism tools like linters, code analyzers, and documentation generators use to understand source code without actually running it.



**Output to File or Printer**



Absolutely. In fact, I'd recommend writing to a file rather than the console once your project gets beyond a few files.



Option 1: Redirect all output to a text file



Replace your print() calls with file.write():



def scan\_python\_file(filepath, output\_file):

&#x20;   with open(filepath, "r", encoding="utf-8") as f:

&#x20;       tree = ast.parse(f.read())



&#x20;   output\_file.write(f"\\nFILE: {filepath}\\n")



&#x20;   for node in tree.body:



&#x20;       if isinstance(node, ast.ClassDef):

&#x20;           output\_file.write(f"CLASS: {node.name}\\n")



&#x20;       elif isinstance(node, ast.FunctionDef):

&#x20;           output\_file.write(f"FUNCTION: {node.name}\\n")



&#x20;       elif isinstance(node, ast.Assign):

&#x20;           for target in node.targets:

&#x20;               if isinstance(target, ast.Name):

&#x20;                   output\_file.write(f"VARIABLE: {target.id}\\n")





Then:



with open("project\_report.txt", "w", encoding="utf-8") as report:

&#x20;   scan\_project(".", report)





You will get:



project\_report.txt





containing the results.



Option 2: Print AND write to file



I use this pattern a lot:



def log(text, file):

&#x20;   print(text)

&#x20;   file.write(text + "\\n")





Then:



log(f"CLASS: {node.name}", report)





Everything goes both places.



Option 3: CSV output



Useful if you want to sort or filter later:



import csv



with open("project\_report.csv", "w", newline="") as f:

&#x20;   writer = csv.writer(f)



&#x20;   writer.writerow(\["File", "Type", "Name"])



&#x20;   writer.writerow(\[filepath, "Class", node.name])





Result:



File,Type,Name

person.py,Class,Person

person.py,Method,full\_name

student.py,Class,Student





Open directly in Excel.



Option 4: JSON output (my favorite for code analysis)

import json



report = {

&#x20;   "person.py": {

&#x20;       "classes": \["Person"],

&#x20;       "functions": \[],

&#x20;       "variables": \["VERSION"]

&#x20;   }

}



with open("project\_report.json", "w") as f:

&#x20;   json.dump(report, f, indent=4)





Result:



{

&#x20;   "person.py": {

&#x20;       "classes": \["Person"],

&#x20;       "functions": \[],

&#x20;       "variables": \["VERSION"]

&#x20;   }

}





Very easy for another Python program to read later.



Option 5: HTML report



Since you're learning Python and thinking about project structure, a surprisingly nice trick is to output HTML:



report.write("<h1>Project Report</h1>")

report.write(f"<h2>{filepath}</h2>")

report.write(f"<p>Class: {node.name}</p>")





Then open:



project\_report.html





in your browser.



For a project of 20-50 source files, an HTML report with collapsible sections becomes a pretty decent mini documentation system.



Option 6: Send directly to printer



On Windows:



import os



os.startfile("project\_report.txt", "print")





or



os.startfile("project\_report.html", "print")





though honestly I'd generate the file first, inspect it, then print. Saves paper when your scanner finds 500 methods you forgot were there. 😄



For someone like you who is building larger Python projects and trying to understand what's in the codebase, I'd lean toward JSON output for machine processing and HTML output for human reading. That's essentially the path many professional documentation tools take.



Markdown 

