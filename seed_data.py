from app import app, db
from models import Lesson, Quiz, Question
lesson_data = [
    {
        "title": "Introduction to Python",
        "content": """
Python is a high-level, interpreted programming language created by Guido van Rossum and first released in 1991.
It emphasizes readability and simplicity, making it one of the best choices for beginners as well as professionals.

Why Python?  
- Easy to learn and write (syntax close to English).  
- Open-source and free.  
- Cross-platform (Windows, macOS, Linux).  
- Huge community and extensive libraries.  

Applications of Python:  
1. Web Development (Django, Flask).  
2. Data Science & Machine Learning (NumPy, Pandas, Scikit-learn, TensorFlow).  
3. Automation (scripting, testing).  
4. Desktop/Mobile Apps (Kivy, PyQt).  
5. Game Development (Pygame).  

Fun fact: Python is named after “Monty Python’s Flying Circus,” not the snake!
""",
        "sample_code": "print('Welcome to Python!')"
    },
    {
        "title": "Variables and Data Types",
        "content": """
Variables are containers for data. Python does not require explicit declaration — type is assigned automatically.

Examples:
x = 5          # integer
y = 3.14       # float
name = "Alice" # string
is_active = True  # boolean

Rules for Variable Names:
- Must start with a letter or underscore (_)
- Cannot start with a number
- Can contain letters, numbers, and underscores
- Case-sensitive

Common Data Types:
- int (whole numbers)
- float (decimal numbers)
- str (text)
- bool (True/False)
- list, tuple, dict, set
- NoneType
""",
        "sample_code": "x = 10\ny = 3.14\nname = 'Alice'\nis_active = True\nprint(x, y, name, is_active)"
    },
    {
        "title": "Numbers and Math Operations",
        "content": """
Python supports integer, float, and complex numbers.

Arithmetic Operators:
- Addition (+): 5 + 3 → 8
- Subtraction (-): 5 - 3 → 2
- Multiplication (*): 5 * 3 → 15
- Division (/): 5 / 2 → 2.5
- Floor Division (//): 5 // 2 → 2
- Modulus (%): 5 % 2 → 1
- Exponent (**): 2 ** 3 → 8

The math module adds extra features like:
- math.sqrt(16) → 4.0
- math.pi → 3.14159
""",
        "sample_code": "import math\nprint(5 + 3, 5 - 3, 5 * 3, 5 / 2)\nprint(5 % 2, 2 ** 3, 5 // 2)\nprint(math.sqrt(16), math.pi)"
    },
    {
        "title": "Strings",
        "content": """
Strings represent text in Python.

Examples:
s = "Hello"
s2 = 'World'
s3 = '''Multiline
string'''

String Operations:
- Concatenation: "Hello" + " World"
- Repetition: "Hi" * 3 → "HiHiHi"
- Indexing: s[0] → 'H'
- Slicing: s[0:3] → 'Hel'

Useful Methods:
- len(s) → length
- s.upper(), s.lower()
- s.strip() → removes spaces
- s.replace("a", "b")
- s.split(" ") → splits into list
""",
        "sample_code": "s = 'Python'\nprint(s[0], s[-1])\nprint(s[0:4])\nprint(len(s))\nprint(s.upper())\nprint(s.replace('P', 'J'))"
    },
   {
        "title": "Lists",
        "content": "A list in Python is an ordered, mutable collection used to store multiple items in a single variable.\n\n"
                   "✅ Key Features of Lists:\n"
                   "- Ordered: Items have a defined order.\n"
                   "- Mutable: You can change, add, or remove items after the list is created.\n"
                   "- Can contain different data types (numbers, strings, objects, etc.).\n\n"
                   "✅ Common List Operations:\n"
                   "- Accessing elements using indexes.\n"
                   "- Adding elements using append() or insert().\n"
                   "- Removing elements using remove() or pop().\n"
                   "- Iterating with loops.\n"
                   "- Checking membership with 'in'.\n\n"
                   "Lists are widely used because they are flexible and easy to manipulate.",
        "sample_code": "fruits = ['apple', 'banana', 'cherry']\n"
                       "fruits.append('orange')\n"
                       "print(fruits)\n"
                       "print(fruits[1])  # Access second element"
    },

   {
        "title": "Tuples and Sets",
        "content": "Python provides Tuples and Sets as built-in data structures:\n\n"
                   "✅ Tuples:\n"
                   "- Ordered and immutable collections.\n"
                   "- Defined with parentheses ( ).\n"
                   "- Faster than lists due to immutability.\n"
                   "- Commonly used for fixed collections of data.\n\n"
                   "✅ Sets:\n"
                   "- Unordered, mutable collections of unique elements.\n"
                   "- Defined with curly braces { }.\n"
                   "- Do not allow duplicates.\n"
                   "- Useful for mathematical operations like union, intersection, and difference.",
        "sample_code": "nums = (1, 2, 3, 4)\n"
                       "print(nums[0])  # Access tuple element\n\n"
                       "unique = {1, 2, 2, 3}\n"
                       "print(unique)  # Duplicates removed automatically"
    },
    {
        "title": "Dictionaries",
        "content": """
Dictionaries store data as key-value pairs. Dictionaries are unordered collections in Python that store data as key-value pairs.


Example:
student = {"name": "Alice", "age": 21, "grade": "A"}

Operations:
- Access: student["name"]
- Update: student["age"] = 22
- Add: student["subject"] = "Math"
- Delete: del student["grade"]
- Keys/Values: student.keys(), student.values()
                   "✅ Key Features:\n"
                   "- Keys must be unique and immutable (strings, numbers, tuples).\n"
                   "- Values can be of any type and can repeat.\n"
                   "- Dictionaries are mutable.\n\n"
                   "✅ Usage Examples:\n"
                   "- Storing user information.\n"
                   "- Representing JSON-like structured data.\n"
                   "- Fast lookups using keys.",  """,
        "sample_code": "person = {'name': 'Alice', 'age': 25}\n"
                       "print(person['name'])\n"
                       "person['age'] = 26\n"
                       "print(person)"
    },   
    {
        "title": "Conditional Statements",
        "content": """
Conditional statements allow decision-making.

if condition:
    # code
elif condition:
    # code
else:
    # code

Comparison Operators:
- ==, !=
- >, <, >=, <=

Logical Operators:
- and, or, not
"Conditional statements in Python allow you to make decisions based on certain conditions. "
                   "The most common conditional statements are `if`, `elif`, and `else`. "
                   "They help control the flow of execution depending on logical tests.\n\n"
                   "Example:\n"
                   "if age >= 18:\n"
                   "    print('You are an adult')\n"
                   "elif age > 12:\n"
                   "    print('You are a teenager')\n"
                   "else:\n"
                   "    print('You are a child')\n\n"
                   "Conditional expressions (ternary operators) are also supported in Python, allowing compact "
                   "decision making: `result = 'Pass' if score >= 50 else 'Fail'`."
""",
        "sample_code": "x = 10\nif x > 0:\n    print('Positive')\nelif x == 0:\n    print('Zero')\nelse:\n    print('Negative')"
    },
    {
        "title": "Loops",
        "content": """
Loops are used to repeat code.

For Loop:
for i in range(5):
    print(i)

While Loop:
i = 0
while i < 5:
    print(i)
    i += 1

Keywords:
- break → exit loop
- continue → skip iteration
- pass → do nothing
Loops are used to execute a block of code repeatedly. Python supports `for` loops and `while` loops.\n\n
                   👉 For loops are commonly used to iterate over sequences like lists, tuples, strings, or ranges:\n
                   for num in range(5):\n
                       print(num)\n\n
                   👉 While loops execute as long as a condition remains true:\n
                   count = 0\n
                   while count < 5:\n
                       print(count)\n
                       count += 1\n\n
                   Python also supports `break` (exit loop), `continue` (skip iteration), and `else` clause with loops.
""",
        "sample_code": "for i in range(5):\n    print(i)\n\ni = 0\nwhile i < 5:\n    print(i)\n    i += 1"
    },
    {
        "title": "Functions",
        "content": """
Functions in Python allow you to organize code into reusable blocks. 
                   They are defined using the `def` keyword and can take parameters, return values, or be anonymous 
                   using `lambda`.\n\n
                   Example:\n
                   def greet(name):\n
                       return f'Hello, {name}'\n\n
                   Python supports default arguments, keyword arguments, variable-length arguments (`*args` and `**kwargs`), 
                   and recursive functions. Functions improve readability, reusability, and modularity of code.
Functions group reusable code.

Syntax:
def function_name(parameters):
    # code
    return value

Examples:
def greet(name):
    return "Hello " + name

def add(a, b=5):
    return a + b
""",
        "sample_code": "def greet(name):\n    return 'Hello ' + name\n\nprint(greet('Alice'))\n\nprint((lambda x: x*x)(5))"
    },
    {
        "title": "Modules",
        "content": """
        A module in Python is simply a file containing Python code (functions, classes, variables) 
                   that can be imported and reused. Modules help organize large programs into manageable pieces.\n\n
                   Example:\n
                   import math\n
                   print(math.sqrt(16))  # 4.0\n\n
                   You can also create your own module (e.g., `mymodule.py`) and import it with `import mymodule`. 
                   Python also has a vast standard library and supports third-party modules via `pip`.
A module is a file with Python code (functions, classes, variables).
You can import and reuse modules.

import math
import random as r
from math import sqrt
""",
        "sample_code": "import math\nprint(math.sqrt(25))\n\nimport random\nprint(random.randint(1, 10))"
    },
    {
        "title": "File Handling",
        "content": """
Python allows you to work with files for reading and writing data. 
                   The `open()` function is used along with file modes (`'r'`, `'w'`, `'a'`, `'b'`).\n\n
                   Example:\n
                   with open('example.txt', 'w') as f:\n
                       f.write('Hello, world!')\n\n
                   with open('example.txt', 'r') as f:\n
                       content = f.read()\n
                       print(content)\n\n
                   Using `with` ensures files are properly closed. Python also supports handling binary files, 
                   CSV, JSON, and working with external libraries like `pandas` for advanced file operations.
Python allows reading/writing files.

Modes:
- 'r' → read
- 'w' → write (overwrites)
- 'a' → append
- 'b' → binary

With Statement:
with open('file.txt', 'w') as f:
    f.write('Hello')
""",
        "sample_code": "with open('example.txt', 'w') as f:\n    f.write('Hello World')\n\nwith open('example.txt', 'r') as f:\n    print(f.read())"
    },
    {
        "title": "Exception Handling",
        "content": """
 Exceptions occur when errors interrupt normal program execution. 
                   Python uses `try`, `except`, `else`, and `finally` blocks to gracefully handle errors.\n\n
                   Example:\n
                   try:\n
                       result = 10 / 0\n
                   except ZeroDivisionError:\n
                       print('You cannot divide by zero!')\n
                   finally:\n
                       print('This block always executes.')\n\n
                   You can raise exceptions using `raise`, define custom exceptions by inheriting from `Exception`, 
                   and catch multiple errors with tuple syntax.
Errors can be caught using try-except.

try:
    x = int('abc')
except ValueError:
    print('Invalid conversion')

Finally block always runs.
""",
        "sample_code": "try:\n    print(10 / 0)\nexcept ZeroDivisionError:\n    print('Cannot divide by zero')\nfinally:\n    print('Done')"
    },
    {
        "title": "Classes and Objects",
        "content": """
Python is an object-oriented programming language. Classes are blueprints for creating objects.
They encapsulate data (attributes) and behavior (methods).

Example:
class Car:
    def __init__(self, brand, model):
        self.brand = brand
        self.model = model

    def drive(self):
        print(f'{self.brand} {self.model} is driving!')

car1 = Car('Toyota', 'Corolla')
car1.drive()

Python also supports class variables, instance variables, and special methods like `__str__()` and `__repr__()`.
Python is object-oriented.

class Person:
    def __init__(self, name):
        self.name = name
    def greet(self):
        return 'Hello ' + self.name

Objects are instances of classes.
""",
        "sample_code": "class Person:\n    def __init__(self, name):\n        self.name = name\n    def greet(self):\n        return 'Hello ' + self.name\n\np = Person('Alice')\nprint(p.greet())"
    },
    {
        "title": "Inheritance",
        "content": """
Inheritance allows classes to derive properties and methods from another class.
This promotes reusability and extensibility.

Example:
class Animal:
    def speak(self):
        print('This is an animal.')

class Dog(Animal):
    def speak(self):
        print('Woof!')

dog = Dog()
dog.speak()

Python supports single inheritance, multiple inheritance, and use of `super()` to call parent methods.

Inheritance lets one class use another class’s properties/methods.

class Animal:
    def sound(self):
        print('Some sound')

class Dog(Animal):
    def sound(self):
        print('Bark')
""",
        "sample_code": "class Animal:\n    def sound(self):\n        print('Some sound')\n\nclass Dog(Animal):\n    def sound(self):\n        print('Bark')\n\nDog().sound()"
    },
    {
        "title": "Polymorphism",
        "content": """
Polymorphism means 'many forms.' In Python, it refers to the ability of different objects
to respond to the same method in different ways.

Example:
class Bird:
    def fly(self):
        print('Bird is flying.')

class Airplane:
    def fly(self):
        print('Airplane is flying.')

for obj in (Bird(), Airplane()):
    obj.fly()

Polymorphism improves code flexibility and allows designing functions that can work with multiple object types.
Polymorphism allows different classes to use the same method name with different behavior.

Example:
for animal in [Dog(), Cat()]:
    animal.sound()
""",
        "sample_code": "class Cat:\n    def sound(self):\n        print('Meow')\n\nclass Dog:\n    def sound(self):\n        print('Bark')\n\nfor animal in [Cat(), Dog()]:\n    animal.sound()"
    },
    {
        "title": "Encapsulation",
        "content": """
Encapsulation is the principle of restricting direct access to some of an object’s data.
It bundles attributes and methods into a single unit (class). Python uses naming conventions like `_protected` and `__private` to suggest restricted access.

Example:
class BankAccount:
    def __init__(self, balance):
        self.__balance = balance

    def deposit(self, amount):
        self.__balance += amount

    def get_balance(self):
        return self.__balance

Encapsulation ensures data integrity and prevents misuse.
Encapsulation hides details inside a class.

Private attributes use underscore:
self._balance = 0
""",
        "sample_code": "class Bank:\n    def __init__(self):\n        self._balance = 0\n    def deposit(self, amount):\n        self._balance += amount\n    def get_balance(self):\n        return self._balance\n\nb = Bank()\nb.deposit(100)\nprint(b.get_balance())"
    },
    {
    "title": "Recursion",
    "content": """
Recursion occurs when a function calls itself to solve smaller instances of a problem.
It is commonly used for tasks that can be broken down into similar subproblems,
like factorials, Fibonacci numbers, or traversing nested data structures.

Example: Factorial
def fact(n):
    if n == 0:          # Base case
        return 1
    return n * fact(n-1)  # Recursive call

Explanation:
- Base case: stops the recursion (n == 0)
- Recursive step: calls the same function with a smaller value
Recursion is elegant but can lead to stack overflow if too deep.
Tail recursion optimization is not supported by default in Python.
""",
    "sample_code": """def fact(n):
    if n == 0:
        return 1
    return n * fact(n-1)

print(fact(5))  # Output: 120
"""
    },
    {
    "title": "Lambda and Map/Filter/Reduce",
    "content": """
Lambda functions are small anonymous functions defined using the lambda keyword.
They can take any number of arguments but return a single expression.

map(function, iterable) → applies a function to each element of an iterable and returns a new iterable.
filter(function, iterable) → filters elements of an iterable based on a function that returns True/False.
reduce(function, iterable) → applies a function cumulatively to the items of an iterable, reducing it to a single value.

Examples:
- Lambda:
square = lambda x: x*x
print(square(5))  # 25

- Map:
nums = [1, 2, 3, 4]
squares = list(map(lambda x: x*x, nums))
print(squares)  # [1, 4, 9, 16]

- Filter:
evens = list(filter(lambda x: x%2==0, nums))
print(evens)  # [2, 4]

- Reduce:
from functools import reduce
prod = reduce(lambda x, y: x*y, nums)
print(prod)  # 24

These tools allow concise functional-style programming in Python.
""",
    "sample_code": """nums = [1, 2, 3, 4]

# Lambda function
square = lambda x: x*x
print(square(5))  # 25

# Map
squares = list(map(lambda x: x*x, nums))
print(squares)  # [1, 4, 9, 16]

# Filter
evens = list(filter(lambda x: x%2==0, nums))
print(evens)  # [2, 4]

# Reduce
from functools import reduce
prod = reduce(lambda x, y: x*y, nums)
print(prod)  # 24
"""
    },

    {
        "title": "Generators and Iterators",
        "content": """
Iterators are objects that allow traversal through elements of a collection one at a time using `iter()` and `next()`.
Generators are a simpler way to create iterators using the `yield` keyword.

Example of Iterator:
nums = [1, 2, 3]
it = iter(nums)
print(next(it))  # 1

Example of Generator:
def countdown(n):
    while n > 0:
        yield n
        n -= 1

for num in countdown(5):
    print(num)

Generators are memory efficient and allow lazy evaluation.
Iterators → objects that can be looped.
Generators → functions with 'yield'.

Example:
def gen():
    yield 1
    yield 2
""",
        "sample_code": "def gen():\n    yield 1\n    yield 2\n\nfor i in gen():\n    print(i)"
    }
]

# # ---------------- LESSONS ----------------
# lesson_data = [
#     {
#         "title": "Introduction to Python",
#         "content": "What is Python?"
#                    "Python is a popular programming language. It was created by Guido van Rossum, and released in 1991."

#                      "It is used for:"

#                     "web development (server-side),"
#                     "software development,"
#                     "mathematics,"
#                     "system scripting."
#                     " What can Python do?"
#                      "Python can be used on a server to create web applications."
#                      "Python can be used alongside software to create workflows."
#                      "Python can connect to database systems. It can also read and modify files."
#                      "Python can be used to handle big data and perform complex mathematics."
#                      "Python can be used for rapid prototyping, or for production-ready software development.",

#         "sample_code": "print('Hello, Python!')"
#     },
#     {
#         "title": "Variables and Data Types",
#         "content": "Variables:"
#         "Variables are containers for storing data values."

#         "Creating Variables:"
#         "Python has no command for declaring a variable."

#         "A variable is created the moment you first assign a value to it."
    
#         "sample_code": "x = 10\ny = 3.14\nname = 'Alice'\nis_active = True"
#     },
#     {
#         "title": "Numbers and Math Operations",
#         "content": "Python supports arithmetic operations: +, -, *, /, %, **, //. "
#                    "These work with integers and floating-point numbers.",
#         "sample_code": "a = 10\nb = 3\nprint(a + b, a - b, a * b, a / b, a % b, a ** b, a // b)"
#     },
#     {
#         "title": "Strings and String Methods",
#         "content": "Strings are sequences of characters. They support operations like concatenation, slicing, and "
#                    "methods such as lower(), upper(), replace(), and split().",
#         "sample_code": "text = 'Hello World'\nprint(text.lower())\nprint(text.replace('World','Python'))"
#     },
#     {
#         "title": "Lists",
#         "content": "Lists are ordered, mutable collections that can store elements of different types.",
#         "sample_code": "fruits = ['apple', 'banana', 'cherry']\nfruits.append('orange')\nprint(fruits)"
#     },
#     {
#         "title": "Tuples and Sets",
#         "content": "Tuples are immutable sequences, while sets are unordered collections of unique elements.",
#         "sample_code": "nums = (1, 2, 3)\nunique = {1, 2, 2, 3}\nprint(nums)\nprint(unique)"
#     },
#     {
#         "title": "Dictionaries",
#         "content": "Dictionaries store key-value pairs. Keys must be unique and immutable.",
#         "sample_code": "person = {'name':'Alice','age':25}\nprint(person['name'])"
#     },
#     {
#         "title": "Conditionals",
#         "content": "Conditionals (if, elif, else) are used for decision-making.",
#         "sample_code": "x = 5\nif x > 0:\n    print('Positive')\nelif x == 0:\n    print('Zero')\nelse:\n    print('Negative')"
#     },
#     {
#         "title": "For Loops",
#         "content": "For loops are used to iterate over sequences such as lists or strings.",
#         "sample_code": "for i in range(5):\n    print(i)"
#     },
#     {
#         "title": "While Loops",
#         "content": "While loops continue execution as long as the condition is true.",
#         "sample_code": "count = 0\nwhile count < 5:\n    print(count)\n    count += 1"
#     },
#     {
#         "title": "Functions",
#         "content": "Functions are reusable blocks of code defined using def.",
#         "sample_code": "def greet(name):\n    return f'Hello {name}'\n\nprint(greet('Alice'))"
#     },
#     {
#         "title": "Lambda Functions",
#         "content": "Lambda functions are small anonymous functions using the lambda keyword.",
#         "sample_code": "square = lambda x: x*x\nprint(square(5))"
#     },
#     {
#         "title": "Modules and Imports",
#         "content": "Modules allow code reuse. Use import to include them.",
#         "sample_code": "import math\nprint(math.sqrt(16))"
#     },
#     {
#         "title": "File I/O",
#         "content": "Python can read and write files using open().",
#         "sample_code": "with open('test.txt','w') as f:\n    f.write('Hello file')"
#     },
#     {
#         "title": "Exceptions",
#         "content": "Exceptions are handled with try-except blocks.",
#         "sample_code": "try:\n    print(10/0)\nexcept ZeroDivisionError:\n    print('Division by zero error!')"
#     },
#     {
#         "title": "Classes and Objects",
#         "content": "Python is object-oriented. Classes define blueprints for objects.",
#         "sample_code": "class Person:\n    def __init__(self,name):\n        self.name=name\n\np = Person('Alice')\nprint(p.name)"
#     },
#     {
#         "title": "Inheritance",
#         "content": "Inheritance allows one class to use attributes and methods of another.",
#         "sample_code": "class Animal:\n    def sound(self):\n        print('Some sound')\n\nclass Dog(Animal):\n    def sound(self):\n        print('Bark')\n\nd = Dog()\nd.sound()"
#     },
#     {
#         "title": "Working with JSON",
#         "content": "JSON is a popular data format. Python provides json module to parse and write JSON.",
#         "sample_code": "import json\ndata = {'name':'Alice','age':25}\nprint(json.dumps(data))"
#     },
#     {
#         "title": "NumPy Basics",
#         "content": "NumPy is a powerful library for numerical computing.",
#         "sample_code": "import numpy as np\narr = np.array([1,2,3])\nprint(arr*2)"
#     },
#     {
#         "title": "Pandas Basics",
#         "content": "Pandas is a data analysis library providing Series and DataFrame.",
#         "sample_code": "import pandas as pd\ndf = pd.DataFrame({'Name':['Alice','Bob'],'Age':[25,30]})\nprint(df)"
#     }
# ]

# ---------------- QUIZZES ----------------
# (Your quiz_data dictionary – from Quiz 1 to Quiz 20 – exactly as you pasted)

quiz_data = [ 
    {
        "title": "Quiz 1: Introduction to Python",
        "questions": [
            {"text": "Who created Python?", "options": "Guido van Rossum\nElon Musk\nJames Gosling\nDennis Ritchie", "correct": 0},
            {"text": "Python is known for?", "options": "Complexity\nReadability\nSpeed\nLow-level programming", "correct": 1},
            {"text": "Which extension do Python files use?", "options": ".txt\n.py\n.java\n.c", "correct": 1},
            {"text": "Is Python interpreted?", "options": "Yes\nNo", "correct": 0}
        ]
    },
    {
        "title": "Quiz 2: Variables and Data Types",
        "questions": [
            {"text": "Which is NOT a Python data type?", "options": "int\nfloat\nreal\nstr", "correct": 2},
            {"text": "Which assignment is valid?", "options": "x == 5\nx = 5\n5 = x\nvar 5", "correct": 1},
            {"text": "Booleans have values?", "options": "True/False\nYes/No\n0/1\nBoth 1 and 2", "correct": 0},
            {"text": "Which type is returned by input()?", "options": "int\nstr\nfloat\nbool", "correct": 1}
        ]
    },
    {
        "title": "Quiz 3: Numbers and Math Operations",
        "questions": [
            {"text": "What is 2 ** 3?", "options": "5\n6\n8\n9", "correct": 2},
            {"text": "What is 10 % 3?", "options": "1\n2\n3\n0", "correct": 1},
            {"text": "What does // do?", "options": "Normal division\nModulo\nFloor division\nExponentiation", "correct": 2},
            {"text": "What is 7 / 2 in Python 3?", "options": "3\n3.0\n3.5\nError", "correct": 2}
        ]
    },
    {
        "title": "Quiz 4: Strings",
        "questions": [
            {"text": "Which operator concatenates strings?", "options": "+\n*\n&\n#", "correct": 0},
            {"text": "'Hello'[1] gives?", "options": "H\ne\nl\nError", "correct": 1},
            {"text": "Which method converts to uppercase?", "options": "upper()\ncapitalize()\nUPPERCASE()\nallcaps()", "correct": 0},
            {"text": "Which method splits a string?", "options": "break()\nsplit()\ncut()\nsep()", "correct": 1}
        ]
    },
    {
        "title": "Quiz 5: Lists",
        "questions": [
            {"text": "Which creates a list?", "options": "[]\n{}\n()\n<>", "correct": 0},
            {"text": "Which adds an item to a list?", "options": "insert()\nappend()\nadd()\nput()", "correct": 1},
            {"text": "Lists are?", "options": "Immutable\nMutable\nUnordered\nStrings", "correct": 1},
            {"text": "fruits[0] gives?", "options": "First element\nSecond element\nLast element\nError", "correct": 0}
        ]
    },
    # ... Continue quizzes up to Quiz 20 (similar pattern) ...
    {
        "title": "Quiz 6: Tuples and Sets",
        "questions": [
            {"text": "Tuples are?", "options": "Mutable\nImmutable\nUnordered\nDynamic", "correct": 1},
            {"text": "Which defines a tuple?", "options": "(1,2,3)\n[1,2,3]\n{1,2,3}\n<1,2,3>", "correct": 0},
            {"text": "Sets allow?", "options": "Duplicates\nUnique elements only\nOrdered elements\nStrings only", "correct": 1},
            {"text": "What is type({1,2,3})?", "options": "list\nset\ntuple\ndict", "correct": 1}
        ]
    },
    {
        "title": "Quiz 7: Dictionaries",
        "questions": [
            {"text": "Dictionaries store data as?", "options": "Index-value\nKey-value\nRow-column\nPairs only", "correct": 1},
            {"text": "Which syntax creates a dictionary?", "options": "[]\n()\n{}\n<>", "correct": 2},
            {"text": "Keys must be?", "options": "Mutable\nImmutable\nDuplicated\nRandom", "correct": 1},
            {"text": "person['name'] accesses?", "options": "Key\nValue\nIndex\nBoth", "correct": 1}
        ]
    },
    {
        "title": "Quiz 8: Conditionals",
        "questions": [
            {"text": "Which keyword starts a conditional?", "options": "if\nelse\nelif\nfor", "correct": 0},
            {"text": "elif means?", "options": "Else If\nElse In Function\nElse Loop\nNone", "correct": 0},
            {"text": "if x=5 is valid?", "options": "Yes\nNo", "correct": 1},
            {"text": "Which executes if all conditions fail?", "options": "if\nelif\nelse\nNone", "correct": 2}
        ]
    },
    {
        "title": "Quiz 9: For Loops",
        "questions": [
            {"text": "Which keyword defines a loop?", "options": "repeat\nloop\nfor\nwhile", "correct": 2},
            {"text": "range(3) gives?", "options": "0 1 2\n1 2 3\n0 1 2 3\nNone", "correct": 0},
            {"text": "Can for loop iterate strings?", "options": "Yes\nNo", "correct": 0},
            {"text": "break stops loop?", "options": "True\nFalse", "correct": 0}
        ]
    },
    {
        "title": "Quiz 10: While Loops",
        "questions": [
            {"text": "While loop runs until?", "options": "Fixed count\nCondition False\nTimeout\nFunction ends", "correct": 1},
            {"text": "Which keyword skips iteration?", "options": "break\nskip\ncontinue\nexit", "correct": 2},
            {"text": "while True means?", "options": "Run once\nInfinite loop\nError\nNo run", "correct": 1},
            {"text": "count += 1 means?", "options": "Increase by 1\nDecrease by 1\nMultiply by 1\nError", "correct": 0}
        ]
    },
    {
        "title": "Quiz 11: Functions",
        "questions": [
            {"text": "Which keyword defines function?", "options": "def\nfunc\nfunction\ndefine", "correct": 0},
            {"text": "Functions may return?", "options": "Only strings\nOnly numbers\nAny value\nNone only", "correct": 2},
            {"text": "Functions improve?", "options": "Readability\nReusability\nOrganization\nAll of the above", "correct": 3},
            {"text": "Return exits function?", "options": "Yes\nNo", "correct": 0}
        ]
    },
    {
        "title": "Quiz 12: Lambda Functions",
        "questions": [
            {"text": "Lambda functions are?", "options": "Named\nAnonymous\nClass-based\nBuilt-in only", "correct": 1},
            {"text": "Syntax: lambda x:", "options": "def\nlambda\nfun\nlam", "correct": 1},
            {"text": "Can lambda return multiple values?", "options": "Yes\nNo", "correct": 1},
            {"text": "square = lambda x: x*x gives?", "options": "Function\nNumber\nLoop\nError", "correct": 0}
        ]
    },
    {
        "title": "Quiz 13: Modules and Imports",
        "questions": [
            {"text": "Which keyword imports modules?", "options": "module\nimport\ninclude\nload", "correct": 1},
            {"text": "math.sqrt(9) gives?", "options": "2\n3\n4\nError", "correct": 1},
            {"text": "Which creates alias?", "options": "import as\nimport with\nimport alias\nmodule alias", "correct": 0},
            {"text": "Python standard library includes?", "options": "math\njson\nos\nAll of these", "correct": 3}
        ]
    },
    {
        "title": "Quiz 14: File I/O",
        "questions": [
            {"text": "Which mode opens file for writing?", "options": "r\nw\na\nrw", "correct": 1},
            {"text": "Which closes file automatically?", "options": "close()\nwith\nend()\nstop()", "correct": 1},
            {"text": "Which reads file?", "options": "read()\nscan()\ninput()\nget()", "correct": 0},
            {"text": "Files are identified using?", "options": "Keys\nNames\nPaths\nAll", "correct": 3}
        ]
    },
    {
        "title": "Quiz 15: Exceptions",
        "questions": [
            {"text": "Which keyword handles exceptions?", "options": "try\nexcept\nthrow\ncatch", "correct": 1},
            {"text": "Division by zero raises?", "options": "ZeroDivisionError\nValueError\nTypeError\nNone", "correct": 0},
            {"text": "finally runs?", "options": "Always\nNever\nOnly on error\nOnly if no error", "correct": 0},
            {"text": "try without except is valid?", "options": "Yes\nNo", "correct": 1}
        ]
    },
    {
        "title": "Quiz 16: Classes and Objects",
        "questions": [
            {"text": "Which keyword defines class?", "options": "object\nclass\ndef\ncls", "correct": 1},
            {"text": "self refers to?", "options": "Class itself\nCurrent instance\nParent class\nNone", "correct": 1},
            {"text": "__init__ is?", "options": "Destructor\nConstructor\nFunction\nLoop", "correct": 1},
            {"text": "Objects are?", "options": "Functions\nInstances of class\nModules\nKeywords", "correct": 1}
        ]
    },
    {
        "title": "Quiz 17: Inheritance",
        "questions": [
            {"text": "Inheritance allows?", "options": "Code duplication\nCode reuse\nErrors\nRandom", "correct": 1},
            {"text": "class Dog(Animal): means?", "options": "Dog inherits Animal\nAnimal inherits Dog\nBoth equal\nError", "correct": 0},
            {"text": "Method overriding means?", "options": "Replace parent method\nDelete method\nCopy method\nNone", "correct": 0},
            {"text": "Python supports?", "options": "Single inheritance\nMultiple inheritance\nBoth\nNone", "correct": 2}
        ]
    },
    {
        "title": "Quiz 18: Working with JSON",
        "questions": [
            {"text": "Which module handles JSON?", "options": "json\npickle\nos\nfile", "correct": 0},
            {"text": "json.dumps converts?", "options": "JSON → dict\ndict → JSON\nlist → set\nNone", "correct": 1},
            {"text": "json.loads converts?", "options": "JSON string → Python object\nPython object → JSON\nlist → dict\nNone", "correct": 0},
            {"text": "Is JSON text format?", "options": "Yes\nNo", "correct": 0}
        ]
    },
    {
        "title": "Quiz 19: NumPy Basics",
        "questions": [
            {"text": "NumPy is used for?", "options": "Web dev\nNumerical computing\nOS\nGraphics", "correct": 1},
            {"text": "np.array([1,2,3])*2 gives?", "options": "[1,2,3,1,2,3]\n[2,4,6]\nError\n[1,4,9]", "correct": 1},
            {"text": "Which function creates array of zeros?", "options": "zeros()\nempty()\nnull()\nNone", "correct": 0},
            {"text": "NumPy arrays are?", "options": "Slow\nFast and efficient\nSame as lists\nNone", "correct": 1}
        ]
    },
    {
        "title": "Quiz 20: Pandas Basics",
        "questions": [
            {"text": "Pandas provides?", "options": "Series and DataFrame\nLists\nTuples\nOnly arrays", "correct": 0},
            {"text": "Which function creates DataFrame?", "options": "pd.frame()\npd.DataFrame()\ncreate()\ndf()", "correct": 1},
            {"text": "Which method shows first rows?", "options": "tail()\nfirst()\nhead()\nshow()", "correct": 2},
            {"text": "Pandas is used for?", "options": "Data analysis\nWeb dev\nAI only\nNone", "correct": 0}
        ]
    }

]

# ---------------- SEEDING ----------------
if __name__ == "__main__":
    with app.app_context():
        db.drop_all()
        db.create_all()

        # Add lessons
        lesson_objs = []
        for l in lesson_data:
            lesson_objs.append(Lesson(title=l["title"], content=l["content"], sample_code=l["sample_code"]))
        db.session.add_all(lesson_objs)
        db.session.flush()  # ensures lesson IDs exist

        # Add quizzes + questions
        for idx, q in enumerate(quiz_data):
            lesson = lesson_objs[idx]  # link quiz to lesson (1-to-1)
            quiz = Quiz(title=q["title"], lesson_id=lesson.id)
            db.session.add(quiz)
            db.session.flush()

            for ques in q["questions"]:
                question = Question(
                    quiz_id=quiz.id,
                    text=ques["text"],
                    options=ques["options"],
                    correct_index=ques["correct"]
                )
                db.session.add(question)

        db.session.commit()
        print("Database seeded successfully!")
