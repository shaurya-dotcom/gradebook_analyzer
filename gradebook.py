# gradebook.py
# Author: Shaurya Gupta
# Date: 27 Oct 2025
# Project: GradeBook Analyzer CLI

print("===== Welcome to GradeBook Analyzer =====")
print("1. Manual Entry")
print("2. Import from CSV (optional)")

# Entry the data of the students

choice = input("Choose option (1 or 2): ")

marks = {}

if choice == "1":
    n = int(input("Enter number of students: "))
    for i in range(n):
        name = input(f"Enter student {i+1} name: ")
        score = float(input(f"Enter marks for {name}: "))
        marks[name] = score
else:
    import csv
    file = input("Enter CSV file name (with .csv): ")
    with open(file, 'r') as f:
        reader = csv.reader(f)
        for row in reader:
            marks[row[0]] = float(row[1])

# Calculate the average marks , median marks , median marks , max score , min score of the students             

def calculate_average(m):
    return sum(m.values()) / len(m)

def calculate_median(m):
    vals = sorted(m.values())
    n = len(vals)
    return (vals[n//2] if n%2==1 else (vals[n//2-1]+vals[n//2])/2)

def find_max_score(m):
    return max(m.values())

def find_min_score(m):
    return min(m.values())

print("\n--- Statistics ---")
print(f"Average: {calculate_average(marks):.2f}")
print(f"Median: {calculate_median(marks)}")
print(f"Highest: {find_max_score(marks)}")
print(f"Lowest: {find_min_score(marks)}")

# Grading and distribution system of assignment  
grades = {}
for name, score in marks.items():
    if score >= 90:
        grades[name] = 'A'
    elif score >= 80:
        grades[name] = 'B'
    elif score >= 70:
        grades[name] = 'C'
    elif score >= 60:
        grades[name] = 'D'
    else:
        grades[name] = 'F'

# Count distribution
dist = {g: list(grades.values()).count(g) for g in 'ABCDF'}
print("\nGrade Distribution:")
for k, v in dist.items():
    print(f"{k}: {v}")

# Passing and failing of student
passed = [name for name, score in marks.items() if score >= 40]
failed = [name for name, score in marks.items() if score < 40]

print(f"\nPassed ({len(passed)}): {passed}")
print(f"Failed ({len(failed)}): {failed}")

# Pass and Fail list
print("\nName\t\tMarks\tGrade")
print("-" * 30)
for n in marks:
    print(f"{n:<10}\t{marks[n]:<7}\t{grades[n]}")
