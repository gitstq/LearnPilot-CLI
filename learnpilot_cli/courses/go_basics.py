"""
Go Basics course for LearnPilot CLI.

Covers basics, functions, and structs.
2 chapters with 2+ exercises each.
"""

COURSE = {
    "id": "go-basics",
    "title": "Go Basics",
    "description": "Learn the fundamentals of Go programming language.",
    "language": "go",
    "difficulty": "beginner",
    "chapters": [
        {
            "id": "go-basics-vars",
            "title": "Variables & Basic Types",
            "lessons": [
                {
                    "id": "go-var-1",
                    "title": "Declare Variables",
                    "description": "Declare a string variable 'language' with value 'Go' and an integer 'version' with value 2024. Print both using fmt.Println.",
                    "starter_code": "// Declare language (string) and version (int)\n// Print both\n",
                    "tests": [
                        {"type": "output_contains", "expected": "Go", "description": "Should print Go"},
                        {"type": "output_contains", "expected": "2024", "description": "Should print 2024"},
                        {"type": "no_error"},
                    ],
                    "hints": [
                        "Use := for short variable declaration",
                        "Example: name := \"value\"",
                    ],
                    "solution": "language := \"Go\"\nversion := 2024\nfmt.Println(language)\nfmt.Println(version)",
                },
                {
                    "id": "go-var-2",
                    "title": "String Formatting",
                    "description": "Create variables name='Gopher' and age=10. Print 'Gopher is 10 years old' using fmt.Printf with %s and %d.",
                    "starter_code": "name := \"Gopher\"\nage := 10\n// Use fmt.Printf to format\n",
                    "tests": [
                        {"type": "output_match", "expected": "Gopher is 10 years old", "description": "Should format correctly"},
                        {"type": "no_error"},
                    ],
                    "hints": [
                        "fmt.Printf uses format verbs: %s for string, %d for integer",
                        "Add \\n at the end for newline",
                    ],
                    "solution": "name := \"Gopher\"\nage := 10\nfmt.Printf(\"%s is %d years old\\n\", name, age)",
                },
                {
                    "id": "go-var-3",
                    "title": "Constants and Iota",
                    "description": "Declare constants for days of the week using iota (Sunday=0, Monday=1, etc.). Print Monday's value.",
                    "starter_code": "// Declare day constants using iota\n// Print Monday\n",
                    "tests": [
                        {"type": "output_match", "expected": "1", "description": "Monday should be 1"},
                        {"type": "no_error"},
                    ],
                    "hints": [
                        "Use const ( ... ) block with iota",
                        "iota starts at 0 and increments for each line",
                    ],
                    "solution": "const (\n    Sunday = iota\n    Monday\n    Tuesday\n)\nfmt.Println(Monday)",
                },
            ],
        },
        {
            "id": "go-functions",
            "title": "Functions & Structs",
            "lessons": [
                {
                    "id": "go-func-1",
                    "title": "Multiple Return Values",
                    "description": "Write a function divide(a, b float64) that returns (result float64, err string). If b==0, return 0 and 'division by zero'. Print divide(10, 3).",
                    "starter_code": "// Define divide function\n// Print divide(10, 3)\n",
                    "tests": [
                        {"type": "output_contains", "expected": "3.333", "description": "10/3 should be approximately 3.333"},
                        {"type": "no_error"},
                    ],
                    "hints": [
                        "Go functions can return multiple values: func f() (int, error)",
                        "Use _, _ = divide(10, 3) to get both return values",
                    ],
                    "solution": "func divide(a, b float64) (float64, string) {\n    if b == 0 {\n        return 0, \"division by zero\"\n    }\n    return a / b, \"\"\n}\n\nresult, _ := divide(10, 3)\nfmt.Println(result)",
                },
                {
                    "id": "go-func-2",
                    "title": "Struct and Methods",
                    "description": "Define a Rectangle struct with Width and Height float64 fields. Add an Area() method. Create a Rectangle{3, 4} and print its area.",
                    "starter_code": "// Define Rectangle struct\n// Add Area method\n// Create instance and print area\n",
                    "tests": [
                        {"type": "output_match", "expected": "12", "description": "3*4 = 12"},
                        {"type": "no_error"},
                    ],
                    "hints": [
                        "type Name struct { Field Type }",
                        "Methods: func (r *Rectangle) Area() float64 { ... }",
                    ],
                    "solution": "type Rectangle struct {\n    Width  float64\n    Height float64\n}\n\nfunc (r Rectangle) Area() float64 {\n    return r.Width * r.Height\n}\n\nrect := Rectangle{Width: 3, Height: 4}\nfmt.Println(rect.Area())",
                },
            ],
        },
    ],
}
