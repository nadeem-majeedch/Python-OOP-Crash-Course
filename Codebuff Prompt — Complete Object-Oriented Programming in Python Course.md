You are an expert Python instructor, Data Science educator, curriculum designer, and Jupyter Notebook developer.

Create a **complete, classroom-ready course on “Object-Oriented Programming (OOP) in Python” for BS Data Science students**.

## Goal
Create one or more well-structured `.ipynb` Jupyter notebooks that can be directly used to teach OOP in a BS Data Science class, starting from absolute beginner concepts and progressing to advanced/expert-level OOP.

## Requirements

### 1. Course Structure
Organize the course logically from beginner → intermediate → advanced → expert.

Cover, at minimum:

1. Introduction to OOP
2. Procedural vs Object-Oriented Programming
3. Why OOP is important in Data Science
4. Classes and Objects
5. Attributes and Methods
6. `self`
7. `__init__()` constructor
8. Instance attributes and methods
9. Class attributes and methods
10. Static methods
11. Encapsulation
12. Public, protected, and private members
13. Name mangling
14. Getters and setters
15. Properties using `@property`
16. Inheritance
17. Single inheritance
18. Multilevel inheritance
19. Multiple inheritance
20. Hierarchical inheritance
21. Method overriding
22. `super()`
23. Polymorphism
24. Duck typing
25. Abstraction
26. Abstract classes
27. `abc` module
28. Abstract methods
29. Special/Magic/Dunder methods
30. `__str__()`
31. `__repr__()`
32. `__len__()`
33. `__eq__()`
34. `__lt__()` and comparison methods
35. Operator overloading
36. Composition
37. Aggregation
38. Association
39. Composition vs inheritance
40. Dependency relationships
41. Dataclasses
42. `@dataclass`
43. Type hints in OOP
44. Class design principles
45. SOLID principles
46. Single Responsibility Principle
47. Open/Closed Principle
48. Liskov Substitution Principle
49. Interface Segregation Principle
50. Dependency Inversion Principle
51. OOP design patterns — introductory level
52. Factory pattern
53. Singleton pattern — explain limitations and appropriate use
54. Strategy pattern
55. Repository pattern
56. Exception handling in classes
57. Custom exceptions
58. Iterators and classes
59. Generators implemented with classes where appropriate
60. Context managers and `__enter__()` / `__exit__()`
61. Callable objects using `__call__()`
62. OOP with modules and packages
63. Testing classes with `unittest` or `pytest`
64. Basic documentation and docstrings
65. Clean-code practices for OOP
66. Common OOP mistakes
67. Common beginner misconceptions
68. Performance and maintainability considerations
69. OOP in Data Science
70. OOP examples involving datasets, preprocessing, models, evaluation, and pipelines
71. A complete mini-project integrating the major OOP concepts

Do not blindly add unnecessary advanced Python features. Keep the material relevant to BS Data Science students.

## 2. Every Concept Must Follow This Teaching Pattern

For EVERY major concept, provide:

### A. Learning Objectives
Clearly state what students should be able to do after learning the concept.

### B. Theory
Explain the concept thoroughly but in student-friendly language.

### C. Key Terms
Define important terminology.

### D. Syntax
Show the general Python syntax where appropriate.

### E. Beginner Example
Provide a simple example that a beginner can understand.

Use:
- meaningful variable/class names
- simple logic
- extensive comments
- expected output
- explanation of the code

### F. Intermediate Example
Provide a slightly more realistic example.

### G. Expert Example
Provide a professional-quality example demonstrating best practices.

The expert example should include:
- appropriate type hints
- docstrings
- meaningful class design
- error handling where appropriate
- comments explaining important decisions
- clean and maintainable code

### H. Data Science Example
Where relevant, connect the concept to Data Science.

Examples may involve:
- Dataset
- DataLoader
- DataPreprocessor
- FeatureEngineer
- Model
- ModelEvaluator
- DataPipeline
- ExperimentTracker
- ML workflow

Use lightweight examples and avoid unnecessary external dependencies.

### I. Common Mistakes
Explain common errors students make and how to avoid them.

### J. Practice Exercise
Give students at least 2 exercises:
- Beginner exercise
- Challenge/expert exercise

Do not immediately provide the solution unless it is part of a separate solution section.

### K. Quick Review
End each major topic with 3–5 key takeaways.

## 3. Notebook Design

Make the notebooks highly readable and professional.

Use Markdown cells extensively.

Use clear hierarchy:

# Course Title
## Module
### Topic
#### Subtopic

Use:
- tables where useful
- bullet points
- numbered explanations
- callouts using Markdown
- code comments
- expected outputs
- diagrams using Mermaid where useful and supported
- examples
- exercises
- recap sections

Do NOT put all content into code cells.

Theoretical explanations must be in Markdown cells.

Code must be placed in executable Python code cells.

## 4. Suggested Notebook Organization

If the course is too large for one notebook, divide it into logical notebooks such as:

01_Introduction_to_OOP.ipynb
02_Classes_Objects_and_Encapsulation.ipynb
03_Inheritance_and_Polymorphism.ipynb
04_Abstraction_and_Advanced_OOP.ipynb
05_Composition_Dataclasses_and_Design.ipynb
06_SOLID_and_Design_Patterns.ipynb
07_Advanced_Python_OOP.ipynb
08_OOP_for_Data_Science.ipynb
09_OOP_Mini_Project.ipynb
10_Final_Exercises_and_Assessment.ipynb

Choose the number of notebooks based on content size and readability.

## 5. Data Science Integration

This is specifically for **BS Data Science students**, so continuously connect OOP concepts to real Data Science workflows.

Include examples such as:

- `Dataset` class
- `DataCleaner` class
- `DataPreprocessor` class
- `FeatureEngineer` class
- `Model` base class
- `RegressionModel`
- `ClassificationModel`
- `ModelEvaluator`
- `MLPipeline`
- `Experiment`
- `DataVisualizer`

Demonstrate how OOP can improve:
- code organization
- reusability
- maintainability
- abstraction
- ML pipelines
- experimentation
- software engineering practices in Data Science

## 6. Complete Capstone Project

Create a complete final project that integrates OOP concepts.

Example:

**Object-Oriented Machine Learning Pipeline**

The project should include suitable classes such as:

`DataLoader`
`DataCleaner`
`FeatureEngineer`
`Model`
`ModelTrainer`
`ModelEvaluator`
`Pipeline`
`ExperimentTracker`

The project should demonstrate:

- encapsulation
- inheritance
- abstraction
- polymorphism
- composition
- dataclasses
- type hints
- exception handling
- clean class design

Explain the architecture before implementing it.

Build the project step-by-step rather than providing one huge code block.

## 7. Assessments

Include:

### Quick Checks
Short conceptual questions throughout the notebooks.

### Coding Exercises
Progressive coding problems.

### MCQs
Include conceptual and code-based MCQs.

### Debugging Exercises
Provide intentionally incorrect OOP code and ask students to identify and fix the problem.

### Design Exercises
Ask students to design appropriate classes for Data Science scenarios.

### Final Assessment
Create a final set of:
- conceptual questions
- coding questions
- debugging questions
- OOP design questions
- Data Science OOP questions

Include a separate instructor solution/answer section where appropriate.

## 8. Teaching Quality

The material should be suitable for classroom teaching.

Assume students:
- know basic Python syntax
- know variables, loops, conditions, functions, lists, dictionaries, and modules
- have limited or no prior OOP knowledge

Do NOT assume prior knowledge of OOP.

Explain concepts progressively.

Avoid unnecessarily complicated code in introductory sections.

For advanced examples, explain why the advanced approach is preferable.

## 9. Code Quality

All Python code must:

- be syntactically correct
- be executable
- follow PEP 8 where practical
- use meaningful names
- include useful comments
- include docstrings for important classes/methods
- avoid unexplained magic numbers
- avoid unnecessary complexity

Run/test every code cell where possible and fix errors.

Ensure outputs shown in the notebook correspond to the code.

## 10. Notebook Metadata

Configure notebooks so they open correctly in Jupyter Notebook/JupyterLab and GitHub.

Use standard `.ipynb` JSON format.

Do not create corrupted or artificially generated notebook files.

## 11. Supporting Files

If useful, create:

- `README.md`
- `requirements.txt`
- sample CSV datasets
- helper Python modules
- project folders
- exercise files
- solution files

Keep dependencies minimal.

Prefer Python standard library unless an external library is genuinely useful.

## 12. README

Create a professional README explaining:

- course title
- target audience
- prerequisites
- learning outcomes
- course structure
- notebook sequence
- how to run the notebooks
- required software
- dependencies
- project structure
- recommended teaching sequence
- assessment strategy

Add navigation links between notebooks where appropriate.

## 13. Final Quality Check

Before finishing:

1. Check that all required OOP concepts are covered.
2. Check that the sequence progresses logically.
3. Check every notebook for broken Markdown.
4. Check every Python code cell for syntax/runtime errors.
5. Check that examples match the explanations.
6. Check that beginner examples are genuinely beginner-friendly.
7. Check that expert examples demonstrate professional practices.
8. Check that Data Science applications are included.
9. Check notebook navigation.
10. Check filenames and folder organization.
11. Check README links.
12. Remove unnecessary repetition.
13. Ensure the course can realistically be taught in a BS Data Science class.

## Final Deliverable

Create the complete course directly in the current project/repository as a clean, organized set of `.ipynb` notebooks and supporting files.

Do not merely describe what should be created. **Actually create the files, populate them with complete content, test the code, and organize the project professionally.**