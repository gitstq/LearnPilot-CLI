"""
JavaScript Basics course for LearnPilot CLI.

Covers variables, functions, and arrays/objects.
3 chapters with 2+ exercises each.
"""

COURSE = {
    "id": "javascript-basics",
    "title": "JavaScript Basics",
    "description": "Learn the fundamentals of JavaScript programming.",
    "language": "javascript",
    "difficulty": "beginner",
    "chapters": [
        {
            "id": "js-variables",
            "title": "Variables & Types",
            "lessons": [
                {
                    "id": "js-var-1",
                    "title": "Declare Variables",
                    "description": "Declare a const name='JavaScript' and a let version=2024. Print both using console.log.",
                    "starter_code": "// Declare const name and let version\n// Print both\n",
                    "tests": [
                        {"type": "output_contains", "expected": "JavaScript", "description": "Should print JavaScript"},
                        {"type": "output_contains", "expected": "2024", "description": "Should print 2024"},
                        {"type": "no_error"},
                    ],
                    "hints": [
                        "Use const for values that don't change",
                        "Use let for values that may change",
                    ],
                    "solution": "const name = 'JavaScript';\nlet version = 2024;\nconsole.log(name);\nconsole.log(version);",
                },
                {
                    "id": "js-var-2",
                    "title": "Template Literals",
                    "description": "Create variables lang='JS' and year=1995. Print 'JS was created in 1995' using template literals.",
                    "starter_code": "const lang = 'JS';\nconst year = 1995;\n// Use template literal to print\n",
                    "tests": [
                        {"type": "output_match", "expected": "JS was created in 1995", "description": "Should use template literal"},
                        {"type": "no_error"},
                    ],
                    "hints": [
                        "Template literals use backticks: `string ${variable}`",
                        "Example: `${name} is ${age} years old`",
                    ],
                    "solution": "const lang = 'JS';\nconst year = 1995;\nconsole.log(`${lang} was created in ${year}`);",
                },
                {
                    "id": "js-var-3",
                    "title": "Arrow Functions",
                    "description": "Create an arrow function add = (a, b) => a + b. Print add(3, 7).",
                    "starter_code": "// Define arrow function add\n// Print add(3, 7)\n",
                    "tests": [
                        {"type": "output_match", "expected": "10", "description": "3 + 7 = 10"},
                        {"type": "no_error"},
                    ],
                    "hints": [
                        "Arrow function syntax: const fn = (params) => expression",
                        "Single expression doesn't need braces or return",
                    ],
                    "solution": "const add = (a, b) => a + b;\nconsole.log(add(3, 7));",
                },
            ],
        },
        {
            "id": "js-control",
            "title": "Control Flow & Loops",
            "lessons": [
                {
                    "id": "js-flow-1",
                    "title": "Ternary Operator",
                    "description": "Given age=20, use a ternary operator to set status='adult' if age>=18, else 'minor'. Print the status.",
                    "starter_code": "const age = 20;\n// Use ternary operator\n// Print status\n",
                    "tests": [
                        {"type": "output_match", "expected": "adult", "description": "20 should be adult"},
                        {"type": "no_error"},
                    ],
                    "hints": [
                        "Ternary: condition ? valueIfTrue : valueIfFalse",
                        "Example: age >= 18 ? 'adult' : 'minor'",
                    ],
                    "solution": "const age = 20;\nconst status = age >= 18 ? 'adult' : 'minor';\nconsole.log(status);",
                },
                {
                    "id": "js-flow-2",
                    "title": "Array forEach",
                    "description": "Given an array colors=['red','green','blue'], use forEach to print each color prefixed with '- '.",
                    "starter_code": "const colors = ['red', 'green', 'blue'];\n// Use forEach to print each color\n",
                    "tests": [
                        {"type": "output_contains", "expected": "- red", "description": "Should print - red"},
                        {"type": "output_contains", "expected": "- green", "description": "Should print - green"},
                        {"type": "output_contains", "expected": "- blue", "description": "Should print - blue"},
                        {"type": "no_error"},
                    ],
                    "hints": [
                        "forEach takes a callback: array.forEach(item => { ... })",
                        "Use console.log('- ' + color) inside the callback",
                    ],
                    "solution": "const colors = ['red', 'green', 'blue'];\ncolors.forEach(color => {\n    console.log('- ' + color);\n});",
                },
            ],
        },
        {
            "id": "js-objects",
            "title": "Objects & Arrays",
            "lessons": [
                {
                    "id": "js-obj-1",
                    "title": "Object Destructuring",
                    "description": "Create an object person={name:'Alice',age:25,city:'Shanghai'}. Use destructuring to extract name and city, then print 'Alice lives in Shanghai'.",
                    "starter_code": "const person = { name: 'Alice', age: 25, city: 'Shanghai' };\n// Destructure and print\n",
                    "tests": [
                        {"type": "output_match", "expected": "Alice lives in Shanghai", "description": "Should destructure correctly"},
                        {"type": "no_error"},
                    ],
                    "hints": [
                        "Destructuring: const { name, city } = object",
                        "Use template literal to format the output",
                    ],
                    "solution": "const person = { name: 'Alice', age: 25, city: 'Shanghai' };\nconst { name, city } = person;\nconsole.log(`${name} lives in ${city}`);",
                },
                {
                    "id": "js-obj-2",
                    "title": "Array Methods - Map and Filter",
                    "description": "Given numbers=[1,2,3,4,5,6], use filter to get even numbers, then map to double them. Print the result.",
                    "starter_code": "const numbers = [1, 2, 3, 4, 5, 6];\n// Filter even, map to double, print\n",
                    "tests": [
                        {"type": "output_match", "expected": "[ 4, 8, 12 ]", "description": "Even numbers doubled: 2*2, 4*2, 6*2"},
                        {"type": "no_error"},
                    ],
                    "hints": [
                        "filter: array.filter(n => n % 2 === 0)",
                        "map: array.map(n => n * 2)",
                        "Chain them: .filter(...).map(...)",
                    ],
                    "solution": "const numbers = [1, 2, 3, 4, 5, 6];\nconst result = numbers.filter(n => n % 2 === 0).map(n => n * 2);\nconsole.log(result);",
                },
            ],
        },
    ],
}
