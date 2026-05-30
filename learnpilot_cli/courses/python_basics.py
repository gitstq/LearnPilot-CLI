"""
Python Basics course for LearnPilot CLI.

Covers variables, control flow, functions, data structures, and OOP.
5 chapters with 3+ exercises each.
"""

COURSE = {
    "id": "python-basics",
    "title": "Python Basics",
    "description": "Learn the fundamentals of Python programming from variables to OOP.",
    "language": "python",
    "difficulty": "beginner",
    "chapters": [
        {
            "id": "variables",
            "title": "Variables & Data Types",
            "lessons": [
                {
                    "id": "var-1",
                    "title": "Create a String Variable",
                    "description": "Create a variable called 'name' and assign it your name as a string, then print it.",
                    "starter_code": "# Create a variable called 'name'\n# Assign your name to it\n# Print the variable\n",
                    "tests": [
                        {"type": "output_contains", "expected": "name", "description": "Output should contain a name"},
                        {"type": "no_error"},
                    ],
                    "hints": [
                        "Use the assignment operator = to create a variable",
                        "Strings are created using single or double quotes",
                    ],
                    "solution": "name = 'Alice'\nprint(name)",
                },
                {
                    "id": "var-2",
                    "title": "Integer and Float",
                    "description": "Create two variables: 'age' as an integer (25) and 'height' as a float (1.75). Print both on separate lines.",
                    "starter_code": "# Create age (integer) and height (float)\n# Print both\n",
                    "tests": [
                        {"type": "output_match", "expected": "25\n1.75", "description": "Should print 25 and 1.75"},
                        {"type": "no_error"},
                    ],
                    "hints": [
                        "Integers are whole numbers: 25",
                        "Floats have decimal points: 1.75",
                    ],
                    "solution": "age = 25\nheight = 1.75\nprint(age)\nprint(height)",
                },
                {
                    "id": "var-3",
                    "title": "Type Conversion",
                    "description": "Convert the string '42' to an integer, add 8 to it, and print the result.",
                    "starter_code": "s = '42'\n# Convert s to int, add 8, and print\n",
                    "tests": [
                        {"type": "output_match", "expected": "50", "description": "Result should be 50"},
                        {"type": "no_error"},
                    ],
                    "hints": [
                        "Use the int() function to convert a string to an integer",
                        "int('42') returns 42",
                    ],
                    "solution": "s = '42'\nresult = int(s) + 8\nprint(result)",
                },
                {
                    "id": "var-4",
                    "title": "String Formatting",
                    "description": "Create variables city='Beijing' and population=21000000, then print: 'Beijing has 21000000 people' using f-string.",
                    "starter_code": "city = 'Beijing'\npopulation = 21000000\n# Use f-string to format the output\n",
                    "tests": [
                        {"type": "output_match", "expected": "Beijing has 21000000 people", "description": "Should use f-string formatting"},
                        {"type": "no_error"},
                    ],
                    "hints": [
                        "f-strings use curly braces: f'{variable}'",
                        "Example: f'{name} is {age} years old'",
                    ],
                    "solution": "city = 'Beijing'\npopulation = 21000000\nprint(f'{city} has {population} people')",
                },
            ],
        },
        {
            "id": "control-flow",
            "title": "Control Flow",
            "lessons": [
                {
                    "id": "flow-1",
                    "title": "If-Else Statement",
                    "description": "Given score=85, print 'Pass' if score >= 60, otherwise print 'Fail'.",
                    "starter_code": "score = 85\n# Write if-else to check if score >= 60\n",
                    "tests": [
                        {"type": "output_match", "expected": "Pass", "description": "85 should pass"},
                        {"type": "no_error"},
                    ],
                    "hints": [
                        "Use if score >= 60: to check the condition",
                        "Don't forget the colon : at the end of if/else lines",
                    ],
                    "solution": "score = 85\nif score >= 60:\n    print('Pass')\nelse:\n    print('Fail')",
                },
                {
                    "id": "flow-2",
                    "title": "For Loop with Range",
                    "description": "Use a for loop to print numbers 1 through 5, each on a new line.",
                    "starter_code": "# Print numbers 1 to 5 using a for loop\n",
                    "tests": [
                        {"type": "output_match", "expected": "1\n2\n3\n4\n5", "description": "Should print 1 to 5"},
                        {"type": "no_error"},
                    ],
                    "hints": [
                        "Use range(1, 6) to get numbers 1 through 5",
                        "range(start, stop) stops before stop",
                    ],
                    "solution": "for i in range(1, 6):\n    print(i)",
                },
                {
                    "id": "flow-3",
                    "title": "While Loop Counter",
                    "description": "Use a while loop to count from 10 down to 1, printing each number.",
                    "starter_code": "# Count down from 10 to 1\n",
                    "tests": [
                        {"type": "output_match", "expected": "10\n9\n8\n7\n6\n5\n4\n3\n2\n1", "description": "Should count down from 10 to 1"},
                        {"type": "no_error"},
                    ],
                    "hints": [
                        "Start with count = 10 and decrement in each iteration",
                        "Use count -= 1 or count = count - 1",
                    ],
                    "solution": "count = 10\nwhile count >= 1:\n    print(count)\n    count -= 1",
                },
                {
                    "id": "flow-4",
                    "title": "Nested Loops - Multiplication Table",
                    "description": "Print a 3x3 multiplication table (1-3) where each row is 'i*j=result'.",
                    "starter_code": "# Print 3x3 multiplication table\n# Format: 1*1=1, 1*2=2, etc.\n",
                    "tests": [
                        {"type": "output_contains", "expected": "1*1=1", "description": "Should contain 1*1=1"},
                        {"type": "output_contains", "expected": "3*3=9", "description": "Should contain 3*3=9"},
                        {"type": "no_error"},
                    ],
                    "hints": [
                        "Use two nested for loops with range(1, 4)",
                        "Use end=' ' in print to stay on the same line, then print() for newline",
                    ],
                    "solution": "for i in range(1, 4):\n    for j in range(1, 4):\n        print(f'{i}*{j}={i*j}', end=' ')\n    print()",
                },
            ],
        },
        {
            "id": "functions",
            "title": "Functions",
            "lessons": [
                {
                    "id": "func-1",
                    "title": "Define and Call a Function",
                    "description": "Define a function greet(name) that returns 'Hello, {name}!'. Call it with 'World' and print the result.",
                    "starter_code": "# Define the greet function\n# Call it with 'World' and print\n",
                    "tests": [
                        {"type": "output_match", "expected": "Hello, World!", "description": "Should greet World"},
                        {"type": "no_error"},
                    ],
                    "hints": [
                        "Use def greet(name): to define the function",
                        "Use return to send back the result",
                    ],
                    "solution": "def greet(name):\n    return f'Hello, {name}!'\n\nprint(greet('World'))",
                },
                {
                    "id": "func-2",
                    "title": "Function with Default Argument",
                    "description": "Define a function power(base, exp=2) that returns base raised to exp. Print power(3) and power(2, 3).",
                    "starter_code": "# Define power(base, exp=2)\n# Print power(3) and power(2, 3)\n",
                    "tests": [
                        {"type": "output_match", "expected": "9\n8", "description": "3^2=9, 2^3=8"},
                        {"type": "no_error"},
                    ],
                    "hints": [
                        "Use ** operator for exponentiation: base ** exp",
                        "Default arguments are set with = in the parameter list",
                    ],
                    "solution": "def power(base, exp=2):\n    return base ** exp\n\nprint(power(3))\nprint(power(2, 3))",
                },
                {
                    "id": "func-3",
                    "title": "Recursive Function - Fibonacci",
                    "description": "Write a recursive function fib(n) that returns the nth Fibonacci number. Print fib(10). (fib(0)=0, fib(1)=1)",
                    "starter_code": "# Define fib(n) recursively\n# Print fib(10)\n",
                    "tests": [
                        {"type": "output_match", "expected": "55", "description": "fib(10) should be 55"},
                        {"type": "no_error"},
                    ],
                    "hints": [
                        "Base cases: fib(0) = 0, fib(1) = 1",
                        "Recursive case: fib(n) = fib(n-1) + fib(n-2)",
                    ],
                    "solution": "def fib(n):\n    if n == 0:\n        return 0\n    if n == 1:\n        return 1\n    return fib(n - 1) + fib(n - 2)\n\nprint(fib(10))",
                },
            ],
        },
        {
            "id": "data-structures",
            "title": "Data Structures",
            "lessons": [
                {
                    "id": "ds-1",
                    "title": "List Operations",
                    "description": "Create a list fruits = ['apple', 'banana', 'cherry']. Add 'date' to the end, remove 'banana', and print the list.",
                    "starter_code": "fruits = ['apple', 'banana', 'cherry']\n# Add 'date', remove 'banana', print\n",
                    "tests": [
                        {"type": "output_match", "expected": "['apple', 'cherry', 'date']", "description": "Should have apple, cherry, date"},
                        {"type": "no_error"},
                    ],
                    "hints": [
                        "Use append() to add to the end of a list",
                        "Use remove() to remove an item by value",
                    ],
                    "solution": "fruits = ['apple', 'banana', 'cherry']\nfruits.append('date')\nfruits.remove('banana')\nprint(fruits)",
                },
                {
                    "id": "ds-2",
                    "title": "Dictionary Access",
                    "description": "Given a student dict with name, age, grade keys. Print the name and grade in format: 'Name: Alice, Grade: A'.",
                    "starter_code": "student = {'name': 'Alice', 'age': 20, 'grade': 'A'}\n# Print name and grade\n",
                    "tests": [
                        {"type": "output_match", "expected": "Name: Alice, Grade: A", "description": "Should print name and grade"},
                        {"type": "no_error"},
                    ],
                    "hints": [
                        "Access dict values with dict[key] or dict.get(key)",
                        "Use f-string to format the output",
                    ],
                    "solution": "student = {'name': 'Alice', 'age': 20, 'grade': 'A'}\nprint(f\"Name: {student['name']}, Grade: {student['grade']}\")",
                },
                {
                    "id": "ds-3",
                    "title": "List Comprehension",
                    "description": "Use list comprehension to create a list of squares for numbers 1-10, then print only the even squares.",
                    "starter_code": "# Create squares list using comprehension\n# Print only even squares\n",
                    "tests": [
                        {"type": "output_match", "expected": "[4, 16, 36, 64, 100]", "description": "Even squares from 1-10"},
                        {"type": "no_error"},
                    ],
                    "hints": [
                        "List comprehension: [expression for item in iterable if condition]",
                        "Use x**2 for square and x**2 % 2 == 0 for even check",
                    ],
                    "solution": "squares = [x**2 for x in range(1, 11)]\neven_squares = [s for s in squares if s % 2 == 0]\nprint(even_squares)",
                },
                {
                    "id": "ds-4",
                    "title": "Set Operations",
                    "description": "Given two sets a={1,2,3,4,5} and b={4,5,6,7,8}, print their union, intersection, and difference (a-b).",
                    "starter_code": "a = {1, 2, 3, 4, 5}\nb = {4, 5, 6, 7, 8}\n# Print union, intersection, difference\n",
                    "tests": [
                        {"type": "output_contains", "expected": "{1, 2, 3, 4, 5, 6, 7, 8}", "description": "Union should contain all elements"},
                        {"type": "output_contains", "expected": "{4, 5}", "description": "Intersection should be {4, 5}"},
                        {"type": "no_error"},
                    ],
                    "hints": [
                        "Union: a | b or a.union(b)",
                        "Intersection: a & b or a.intersection(b)",
                        "Difference: a - b or a.difference(b)",
                    ],
                    "solution": "a = {1, 2, 3, 4, 5}\nb = {4, 5, 6, 7, 8}\nprint(a | b)\nprint(a & b)\nprint(a - b)",
                },
            ],
        },
        {
            "id": "oop",
            "title": "Object-Oriented Programming",
            "lessons": [
                {
                    "id": "oop-1",
                    "title": "Create a Simple Class",
                    "description": "Create a class Dog with __init__(self, name, breed) and a method bark() that returns '{name} says Woof!'. Create an instance and print the bark result.",
                    "starter_code": "# Define the Dog class\n# Create an instance and call bark()\n",
                    "tests": [
                        {"type": "output_contains", "expected": "says Woof!", "description": "Should bark"},
                        {"type": "no_error"},
                    ],
                    "hints": [
                        "__init__ is the constructor method",
                        "Methods take 'self' as the first parameter",
                    ],
                    "solution": "class Dog:\n    def __init__(self, name, breed):\n        self.name = name\n        self.breed = breed\n\n    def bark(self):\n        return f'{self.name} says Woof!'\n\ndog = Dog('Buddy', 'Golden Retriever')\nprint(dog.bark())",
                },
                {
                    "id": "oop-2",
                    "title": "Inheritance",
                    "description": "Create a base class Animal with speak() method. Create Cat class that inherits Animal and overrides speak() to return 'Meow'. Print Cat('Whiskers').speak().",
                    "starter_code": "# Define Animal base class\n# Define Cat subclass\n# Create instance and call speak()\n",
                    "tests": [
                        {"type": "output_match", "expected": "Meow", "description": "Cat should say Meow"},
                        {"type": "no_error"},
                    ],
                    "hints": [
                        "Inheritance: class Cat(Animal):",
                        "Override by defining a method with the same name",
                    ],
                    "solution": "class Animal:\n    def speak(self):\n        return '...'\n\nclass Cat(Animal):\n    def speak(self):\n        return 'Meow'\n\ncat = Cat('Whiskers')\nprint(cat.speak())",
                },
                {
                    "id": "oop-3",
                    "title": "Class Method and Static Method",
                    "description": "Create a Circle class with class method from_diameter(d) that returns a Circle instance with radius d/2. The class should have an area() method. Print area of Circle.from_diameter(10).",
                    "starter_code": "import math\n# Define Circle class\n# with from_diameter class method\n# and area instance method\n",
                    "tests": [
                        {"type": "output_match", "expected": "78.53981633974483", "description": "Area of circle with diameter 10"},
                        {"type": "no_error"},
                    ],
                    "hints": [
                        "Use @classmethod decorator and cls instead of self",
                        "Area = pi * r^2, where r = diameter / 2",
                    ],
                    "solution": "import math\n\nclass Circle:\n    def __init__(self, radius):\n        self.radius = radius\n\n    @classmethod\n    def from_diameter(cls, diameter):\n        return cls(diameter / 2)\n\n    def area(self):\n        return math.pi * self.radius ** 2\n\nc = Circle.from_diameter(10)\nprint(c.area())",
                },
            ],
        },
    ],
}
