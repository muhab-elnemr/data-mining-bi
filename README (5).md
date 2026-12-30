# EDM and PBOL for online learning

A Data Mining and Business Intelligence project on two ideas for online education: Educational Data Mining, to understand and predict student performance, and Project-Based Online Learning, to fix the engagement problem of passive remote learning.

The report argues that final grades alone mislead and make it hard to spot at-risk students early, and that watching recorded lectures produces little participation. It proposes K-means clustering to group students by learning pattern and a CNN to predict grades, paired with project-based work and social collaboration. It then describes the methodology (preprocessing, a clustering tool the report calls Rk2, model training, and a comparative study of 153 students) and the findings, including an average of 82.09 for the project-based group against 74.99 for the traditional class.

## Files

- `EDM-PBOL-Report.pdf` - the presentation version of the report.
- `report-2.pdf` - the written report, eight pages of scanned images with no text layer.
- `notes.docx` - the short Word note the report was built from: introduction, problem, solution and conclusion.
- `preprocess.py` - the preprocessing script. It loads `dataset1.csv`, replaces zeros with NaN, fills numeric columns with the median, and prints the missing-value counts, dtypes and shape. The file path at the top is from the original machine and has to be changed before it runs.
- `dataset1.csv` - the student online-learning dataset: 1000 rows and 15 columns (country, age, gender, education level, field of study, platform, device, learning mode, enrollment date, daily learning hours, quizzes attempted, assignments submitted, completion rate, satisfaction score).

## Requirements

Python 3 with `pandas` and `numpy`.

```
pip install pandas numpy
```
