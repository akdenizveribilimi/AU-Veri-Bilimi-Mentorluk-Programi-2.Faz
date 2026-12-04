# Week 1 - Python Fundamentals

This repository contains the first-week assignment for the Data Science Community.

## Assignment

- Store student information (name, grade, department) in a Python data structure.
- Return students whose grades are above a specified threshold.
- Calculate the average grade for each department.

## Files

- `hafta1_python_temelleri.ipynb`: Step-by-step Jupyter Notebook solution with explanations and basic tests.
- `main.py`: Standalone Python implementation.

## Data structure

Student records are stored as a list of dictionaries. Each dictionary contains:
- `isim`: student name
- `not`: grade
- `bolum`: department

The included student records are fictional examples for demonstrating the solution. Replace them with the data required by your group before submitting, if real student information is expected.

## Run

### Jupyter Notebook

Open `hafta1_python_temelleri.ipynb` in Jupyter Notebook or JupyterLab and run the cells in order.

### Python script

```bash
python main.py
```

No external Python packages are required.

## Functions

### `notun_uzerindeki_ogrenciler(ogrenci_listesi, esik_not)`

Returns students with a grade strictly greater than `esik_not`.

### `bolum_ortalamasini_hesapla(ogrenci_listesi)`

Returns a dictionary containing the average grade for each department.

## Concepts practiced

Variables, strings, lists, dictionaries, Boolean conditions, comparisons, `if` statements, `for` loops, functions, `return`, `sum()`, and `len()`.
