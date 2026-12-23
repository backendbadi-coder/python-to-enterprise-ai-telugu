# Lesson 5: Python Functions

## Overview

This lesson covers Python functions, including function definitions, parameters, return values, argument types, variable scope, and lambda expressions.

## Topics

1. Function definition and function calls
2. Parameters and arguments
3. Return values
4. Multiple return values
5. Default arguments
6. Keyword arguments
7. Variable positional arguments (`*args`)
8. Variable keyword arguments (`**kwargs`)
9. Local and global variable scope
10. Lambda functions
11. Main module execution using `if __name__ == "__main__"`

## Project Structure

```text
lesson-05-functions/
├── README.md
├── function_basics.py
├── function_parameters.py
├── return_values.py
├── default_arguments.py
├── args_kwargs.py
├── variable_scopes.py
├── lambda_functions.py
└── employee_management.py
```

## Requirements

- Python 3.10 or later
- No external dependencies

## Run Examples

```bash
python function_basics.py
python function_parameters.py
python return_values.py
python default_arguments.py
python args_kwargs.py
python variable_scopes.py
python lambda_functions.py
```

## Employee Management Project

The project demonstrates how to organize application logic into reusable functions.

### Features

- Add employees
- Display all employees
- Search employees by ID
- Calculate average salary
- Find the highest-paid employee

### Run

```bash
python employee_management.py
```

## Practice Exercises

1. Write a function that multiplies two numbers.
2. Write a function that checks whether a number is even or odd.
3. Write a function that returns the maximum value from a list.
4. Write a function that calculates an employee's annual salary.
5. Use `*args` to calculate the average of multiple numbers.
6. Use `**kwargs` to display employee details.
7. Write a function that filters employees by department.

## Key Takeaways

- Functions improve code reusability and maintainability.
- Parameters allow functions to accept input.
- Return values allow functions to produce results.
- `*args` accepts variable positional arguments.
- `**kwargs` accepts variable keyword arguments.
- Variable scope determines where variables can be accessed.
- Lambda expressions are useful for short, simple operations.
