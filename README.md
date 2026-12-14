# Student Performance Analysis System

## Project Overview
The Student Performance Analysis System is a data analytics project developed using Python, Pandas, SQL, Matplotlib, and SQLite.

The project analyzes student academic performance, attendance, study hours, grades, and subject-wise results to generate meaningful insights.

**Note:** This project uses a synthetic dataset created for learning and portfolio purposes.

## Dataset
- Total Records: 200 students
- Original Columns: 10
- Cleaned and Processed Columns: 19
- File Format: CSV

## Technologies Used
- Python
- Pandas
- SQL
- SQLite
- Matplotlib
- Excel/CSV

## Key Features
1. Dataset generation and data exploration
2. Data cleaning and preprocessing
3. Missing value and duplicate checking
4. Total marks and percentage calculation
5. Grade classification
6. Subject-wise performance analysis
7. Student support status identification
8. SQL queries for advanced analysis
9. Data visualization and dashboard creation
10. Automated analysis report generation

## Project Structure
```text
Student Performance Analysis/
│
├── data/
│   ├── students.csv
│   └── students_backup.csv
│
├── outputs/
│   ├── cleaned_students.csv
│   ├── student_dashboard.png
│   ├── student_database.db
│   └── student_analysis_report.txt
│
├── generate_dataset.py
├── main.py
├── analysis.py
├── database.py
├── visualization.py
├── dashboard.py
├── report.py
├── README.md
└── requirements.txt
```

## How to Run the Project

Install dependencies:

```bash
pip install -r requirements.txt
```

Run the Python files in this order:

```bash
python generate_dataset.py
python main.py
python analysis.py
python database.py
python visualization.py
python dashboard.py
python report.py
```

## Key Analysis
- Analyzed 200 student records.
- Calculated average percentage and attendance.
- Identified top-performing students.
- Analyzed grade distribution.
- Compared subject-wise average marks.
- Examined study categories and student support status.
- Generated six dashboard visualizations.
## Dashboard Preview

![Student Performance Dashboard](outputs/student_dashboard.png)
## Output
The project generates:
- Cleaned student dataset
- SQLite database
- Six visualization charts
- Student performance dashboard
- Automated text analysis report

## Conclusion
This project demonstrates practical skills in data cleaning, data analysis, SQL querying, data visualization, and report generation using Python.

