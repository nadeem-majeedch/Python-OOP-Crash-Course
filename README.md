# Object-Oriented Programming in Python
### A Complete Classroom-Ready Course for BS Data Science Students

Ten Jupyter notebooks that take students from absolute-beginner OOP concepts to
professional, Data-Science-oriented object-oriented design — with a full capstone
project and a final assessment.

> **Zero required installs.** Every notebook runs on the Python standard library
> alone (no pandas, numpy or sklearn), so the course works in any environment that
> can run Jupyter.

---

## 🎯 Target audience

BS **Data Science** students who:

- know basic Python (variables, loops, conditions, functions, lists, dictionaries, modules);
- have **limited or no prior OOP knowledge**;
- want to build clean, reusable, maintainable Data Science code.

## ✅ Prerequisites

- Python 3.9+ (the course uses `list[str]` type hints, `Self`, dataclasses)
- A way to run Jupyter notebooks:
  - Jupyter Notebook / JupyterLab (`pip install jupyter`), or
  - VS Code with the Jupyter extension, or
  - Google Colab — click the **Open in Colab** badge at the top of any notebook.

> 🚀 **One-click Colab:** every notebook starts with an interactive
> [![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/nadeem-majeedch/Python-OOP-Crash-Course/blob/main/course/01_Introduction_to_OOP.ipynb)
> badge that opens it in Google Colab with zero setup. Notebooks 08 and 09
> download their sample data automatically when it is not on disk.

## 🎓 Learning outcomes

After the course, students can:

1. Explain classes, objects, attributes, methods, encapsulation, inheritance,
   polymorphism, abstraction and composition.
2. Design clean classes with properties, type hints, docstrings and custom errors.
3. Use all inheritance shapes, `super()`/MRO, duck typing and magic methods.
4. Apply the SOLID principles and the Factory, Singleton, Strategy and Repository
   patterns to Data Science code.
5. Build reusable DS components — datasets, cleaners, feature engineers, models,
   evaluators, pipelines and experiment trackers — as well-designed classes.
6. Write `unittest` tests for classes and follow clean-code practices.
7. Complete an object-oriented ML pipeline capstone project.

## 📚 Course structure and notebook sequence

| # | Notebook | Contents | Covers concepts |
|---|----------|----------|-----------------|
| 01 | [Introduction to OOP](course/01_Introduction_to_OOP.ipynb) | Course map; what OOP is; procedural vs OOP; why OOP in DS; classes & objects; attributes & methods; `self` | 1–6 |
| 02 | [Classes, Objects & Encapsulation](course/02_Classes_Objects_and_Encapsulation.ipynb) | `__init__`; instance/class/static members; encapsulation; public/protected/private; name mangling; getters/setters; `@property` | 7–15 |
| 03 | [Inheritance & Polymorphism](course/03_Inheritance_and_Polymorphism.ipynb) | Single/multilevel/multiple/hierarchical inheritance; overriding; `super()`; polymorphism; duck typing | 16–24 |
| 04 | [Abstraction & Magic Methods](course/04_Abstraction_and_Magic_Methods.ipynb) | Abstraction; `abc`; abstract methods; dunders (`__str__`, `__repr__`, `__len__`, `__eq__`, ordering); operator overloading | 25–36 |
| 05 | [Composition, Dataclasses & Design](course/05_Composition_Dataclasses_and_Design.ipynb) | Association/aggregation/composition; composition vs inheritance; dependencies; `@dataclass`; type hints; class design | 37–44 |
| 06 | [SOLID & Design Patterns](course/06_SOLID_and_Design_Patterns.ipynb) | The five SOLID principles; Factory; Singleton; Strategy; Repository | 45–55 |
| 07 | [Advanced Python OOP](course/07_Advanced_Python_OOP.ipynb) | Exceptions in classes; custom exceptions; iterators; generators; context managers; callables; modules/packages; `unittest`; docstrings; clean code; mistakes; misconceptions; performance | 56–68 |
| 08 | [OOP for Data Science](course/08_OOP_for_Data_Science.ipynb) | `Dataset`, `DataLoader`, `DataCleaner`, `DataPreprocessor`, `FeatureEngineer`, `Model` families, `ModelEvaluator`, `MLPipeline`, `ExperimentTracker`, `DataVisualizer` | 69–70 |
| 09 | [Capstone Mini-Project](course/09_OOP_Mini_Project.ipynb) | A complete object-oriented ML pipeline built step by step | 71 |
| 10 | [Final Exercises & Assessment](course/10_Final_Exercises_and_Assessment.ipynb) | Quick checks, MCQs, coding, debugging, design and DS exercises + instructor solutions | all |

Each notebook links to the next one at the bottom; the full course map (with a
Mermaid diagram) is in Notebook 01.

## 🧑‍🏫 Recommended teaching sequence

- **Weeks 1–2:** Notebooks 01–02 (core model + encapsulation). Have students
  hand-write every example.
- **Weeks 3–4:** Notebooks 03–04 (inheritance, polymorphism, abstraction, dunders).
- **Week 5:** Notebook 05 (relationships, dataclasses, design).
- **Week 6:** Notebook 06 (SOLID + patterns) — the most discussion-heavy week.
- **Week 7:** Notebook 07 (advanced features) — good for lab sessions with the
  `unittest` section as an in-class exercise.
- **Week 8:** Notebook 08 (DS integration) — build the components together.
- **Week 9:** Notebook 09 (capstone) — students complete the pipeline in pairs,
  then attempt the extensions in §9.11.
- **Week 10:** Notebook 10 (assessment) — 60-minute final (§10.6) plus grading
  with the instructor solutions (§10.7).

## 📝 Assessment strategy

- **Formative:** every notebook ends with *Practice Exercises* (beginner +
  challenge) whose solutions sit in a dedicated *Instructor Solutions* section at
  the end of each notebook.
- **Summative:** Notebook 10 includes:
  - 25 Quick Check recall questions,
  - 15 MCQs (conceptual + code-reading) with an interactive self-check,
  - 8 progressive coding exercises,
  - 6 debugging exercises (intentional-error cells you can actually run),
  - 4 design exercises,
  - a 60-minute final assessment with a full instructor answer key.

## 🚀 How to run the notebooks

```bash
# 1. Install Jupyter (any Python 3.9+ environment)
pip install jupyter

# 2. Start Jupyter from the repo root
jupyter notebook
```

Then open `course/01_Introduction_to_OOP.ipynb` and follow the links. All code
cells are pre-executed, so GitHub renders every output — but **run each cell
yourself** (Shift+Enter) to learn.

Prefer a browser? Click the **Open in Colab** badge at the top of any notebook
on GitHub — it launches the notebook in Google Colab in one click (no installs).

## 📦 Dependencies

- **Runtime:** Python standard library only.
- **Testing:** `unittest` (stdlib). `pytest` (optional) works with the same tests.
- **Tooling (optional):** `mypy` to check type hints; `nbformat`/`nbconvert` for
  notebook tooling.

See [requirements.txt](requirements.txt).

## 🗂 Project structure

```text
.
├── README.md
├── requirements.txt
├── course/                          # the deliverable notebooks
│   ├── 01_Introduction_to_OOP.ipynb
│   ├── 02_Classes_Objects_and_Encapsulation.ipynb
│   ├── 03_Inheritance_and_Polymorphism.ipynb
│   ├── 04_Abstraction_and_Magic_Methods.ipynb
│   ├── 05_Composition_Dataclasses_and_Design.ipynb
│   ├── 06_SOLID_and_Design_Patterns.ipynb
│   ├── 07_Advanced_Python_OOP.ipynb
│   ├── 08_OOP_for_Data_Science.ipynb
│   ├── 09_OOP_Mini_Project.ipynb
│   ├── 10_Final_Exercises_and_Assessment.ipynb
│   └── data/                        # sample datasets used by the course
│       ├── sample_students.csv
│       └── house_prices.csv
└── tools/                           # build/verification tooling (optional)
    ├── build_notebooks.py           # rebuilds .ipynb from content files
    ├── execute_notebooks.py         # runs every code cell, embeds verified outputs
    └── content/                     # plain-text notebook sources (## CELL: separators)
```

## 🔧 Regenerating the notebooks (optional, maintainers)

The `.ipynb` files are the canonical deliverables, but they are also reproducible:

```bash
# 1. Rebuild all notebooks from tools/content/*.txt
python tools/build_notebooks.py

# 2. Execute every code cell and embed the real outputs (verifies correctness)
python tools/execute_notebooks.py
```

The executor fails loudly if any code cell raises, so a clean run means every cell
is verified. Cells tagged `intentional-error` (debugging exercises) are skipped by
design.

## ✍️ Authoring convention

Every major concept follows the same teaching pattern:

A. Learning Objectives → B. Theory → C. Key Terms → D. Syntax →
E. Beginner Example → F. Intermediate Example → G. Expert Example →
H. Data Science Example → I. Common Mistakes → J. Practice Exercises →
K. Quick Review.

Theory lives in Markdown cells; every example is executable code; outputs shown in
the rendered notebooks were produced by actually running the cells.

## 📄 License

This course is released under the [MIT License](LICENSE). You are free to use,
modify and share it for teaching and learning — including in your own classroom.

© 2026 Dr. Muhammad Nadeem Majeed
