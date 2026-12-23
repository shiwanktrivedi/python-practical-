# Name: Shiwank Trivedi | Roll No: 11385 | Unit: 1 | Question: 1.3
students = []
n = int(input("Enter number of students: "))

for i in range(n):
    print(f"\nStudent {i + 1}")
    roll = input("Roll number: ")
    name = input("Name: ")
    marks = tuple(float(input(f"Marks in subject {j + 1}: ")) for j in range(4))
    students.append((roll, name, marks))

gradebook = tuple(students)  # Nested tuple: immutable record structure
results = []
subject_totals = [0.0] * 4
all_subject_pass = 0

for roll, name, marks in gradebook:
    total = sum(marks)
    percentage = total / 4
    grade = ("A" if percentage >= 80 else
             "B" if percentage >= 70 else
             "C" if percentage >= 60 else
             "D" if percentage >= 40 else "F")
    results.append((roll, name, total, percentage, grade))
    for j, mark in enumerate(marks):
        subject_totals[j] += mark
    if all(mark >= 40 for mark in marks):
        all_subject_pass += 1

ranked = tuple(item[1] for item in sorted(results, key=lambda x: x[3], reverse=True))
topper = max(results, key=lambda x: x[3])
lowest = min(results, key=lambda x: x[3])

print("\n--- STUDENT GRADEBOOK ---")
for roll, name, total, percentage, grade in results:
    print(f"{roll:10} {name:15} Total={total:6.1f} Percentage={percentage:5.1f}% Grade={grade}")
print(f"Class topper: {topper[1]} ({topper[3]:.1f}%)")
print(f"Lowest scorer: {lowest[1]} ({lowest[3]:.1f}%)")
print("Subject-wise averages:", [round(x / n, 2) for x in subject_totals])
print("Students passing all subjects:", all_subject_pass)
print("Ranked names:", ranked)
