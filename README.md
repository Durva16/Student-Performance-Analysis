# Student Academic Performance Analysis

A beginner-friendly Python project that analyzes student marks using **NumPy, Pandas, and Matplotlib**.

## Features
- Loads student marks from `students.csv`.
- Checks and reports missing values.
- Fills missing subject marks using that subject's class average.
- Calculates total marks, average marks, and grades.
- Displays class statistics, subject averages, top performer, and students needing support.
- Creates three charts: student averages, grade distribution, and subject-wise averages.
- Saves calculated results to `student_analysis_results.csv`.

## Grade scale
| Average marks | Grade |
|---|---|
| 90–100 | A |
| 80–89.99 | B |
| 70–79.99 | C |
| 60–69.99 | D |
| 50–59.99 | E |
| Below 50 | F |

## Run using VS Code
1. Install Python.
2. Open this folder in VS Code.
3. Open the terminal in the project folder.
4. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```
5. Run:
   ```bash
   python student_performance.py
   ```

## Run using Google Colab
1. Upload `student_performance.py` and `students.csv` to Colab, or upload the project ZIP and extract it.
2. Install libraries if needed:
   ```python
   !pip install numpy pandas matplotlib
   ```
3. Run the Python file from the extracted project folder:
   ```python
   %run student_performance.py
   ```

## Dataset
The sample dataset contains 10 fictional students and five subjects. One subject mark is intentionally left blank to demonstrate missing-value detection and handling. Replace the sample rows with your own permitted dataset if required.

## Project files
- `student_performance.py` — main Python program
- `students.csv` — sample input dataset
- `requirements.txt` — required libraries
- `charts/` — generated chart images
- `student_analysis_results.csv` — generated results after running the program

## Important
This is an educational sample. The grade thresholds are example rules and can be changed to match your college's grading system.
