# Python Tutorial in Telugu – Lesson 3: Python Collections

Learn Python Collections with practical examples: **List, Tuple, Set, and Dictionary**.

This lesson is part of the Python to Enterprise AI Engineering Telugu learning series.

## 📚 Learning Objectives

After completing this lesson, you will understand:

- What are Python Collections?
- List – Create, access, add, update and remove elements.
- Tuple – Ordered and immutable collections.
- Set – Unique elements and set operations.
- Dictionary – Key-value pairs and dictionary operations.
- Differences between List, Tuple, Set and Dictionary.
- How to use collections in a real-world Employee Management application.

## 🛠️ Prerequisites

- Python 3.12 or newer
- VS Code or any Python IDE
- Basic understanding of Python variables and data types
- Python virtual environment (recommended)

## 📂 Project Structure

```text
lesson-03-collections/
│
├── README.md
├── list_example.py
├── tuple_example.py
├── set_example.py
├── dictionary_example.py
├── employee_collections_project.py
└── exercises.md
```

## What are Python Collections?

Collections are data structures used to store multiple values in a single variable.

Python provides four important built-in collection types:

| Collection | Description | Mutable | Allows Duplicates |
|---|---|---|---|
| List | Ordered collection | Yes | Yes |
| Tuple | Ordered collection | No | Yes |
| Set | Collection of unique elements | Yes | No |
| Dictionary | Key-value pairs | Yes | Keys must be unique |

### Telugu Explanation

Collections అంటే multiple values ని ఒకే variable లో store చేయడానికి ఉపయోగించే data structures.

ఉదాహరణకు ఒక company లో 100 మంది employees ఉంటే, ప్రతి employee కోసం separate variables create చేయడం practical కాదు.

అందుకే List, Tuple, Set మరియు Dictionary ఉపయోగిస్తాం.

# List vs Tuple vs Set vs Dictionary

| Feature | List | Tuple | Set | Dictionary |
|---|---|---|---|---|
| Syntax | `[]` | `()` | `{}` | `{key: value}` |
| Ordered | Yes | Yes | No positional order | Yes |
| Mutable | Yes | No | Yes | Yes |
| Duplicates | Yes | Yes | No | Keys must be unique |
| Indexing | Yes | Yes | No | By key |
| Main use | Collection of items | Fixed collection | Unique items | Key-value data |

### When Should You Use Each?

- **List:** When you need an ordered collection that can change.
- **Tuple:** When you need a fixed collection of values.
- **Set:** When you need unique values or set operations.
- **Dictionary:** When you need to represent structured key-value data.

---

### Run the Project

```bash
python employee_collections_project.py
```

### Project Architecture

```text
Employee Management
        |
        v
    employees
      (List)
        |
        v
  Employee Records
   (Dictionary)
        |
        +---- Employee Skills (List)
        |
        +---- Unique Departments (Set)
        |
        +---- Unique Skills (Set)
```

---

## Expected Learning Outcome

After completing these exercises, you should be able to:

- Create and manipulate Python collections.
- Choose the right collection for a requirement.
- Work with structured employee and product records.
- Process JSON-like data structures.
- Write basic data manipulation logic.

---

**GitHub Repository:** https://github.com/backendbadi-coder/python-to-enterprise-ai-telugu.

---

# What's Next?

In the next lesson, we will learn:

**Python Conditions and Loops**

- if, elif and else
- for loop
- while loop
- range()
- break and continue
- enumerate()
- List filtering
- Employee salary filtering project

Our goal is to progressively build Python backend applications and eventually move toward Enterprise AI Engineering.

---

## Learning Series

**Python to Enterprise AI Engineering – Telugu**

Learn Python, FastAPI, RAG, MCP, AI Agents and enterprise integrations through practical coding projects.

Happy Coding! 🚀