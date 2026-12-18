# Name: Ritik Kumar Singh
# Roll Number: RU-25-11184
# Unit: 1
# Question Number: 1.3

students = []
n = int(input("Enter number of students: "))

for i in range(n):
    print(f"\nStudent {i + 1}")
    roll = input("Roll number: ")
    name = input("Name: ")
    marks = tuple(float(input(f"Marks in subject {j + 1}: ")) for j in range(4))
    students.append((roll, name, marks))

def grade(percentage):
    if percentage >= 90:
        return "A"
    elif percentage >= 75:
        return "B"
    elif percentage >= 60:
        return "C"
    elif percentage >= 40:
        return "D"
    return "F"

results = []
subject_totals = [0, 0, 0, 0]
passed_all = 0

print("\n--- STUDENT RESULT ---")
for roll, name, marks in students:
    total = sum(marks)
    percentage = total / 4
    letter = grade(percentage)
    results.append((name, percentage))
    for j in range(4):
        subject_totals[j] += marks[j]
    if all(mark >= 40 for mark in marks):
        passed_all += 1
    print(f"{roll} | {name} | Total: {total:.1f}/400 | "
          f"Percentage: {percentage:.2f}% | Grade: {letter}")

if students:
    topper = max(results, key=lambda item: item[1])
    lowest = min(results, key=lambda item: item[1])
    print("\nClass topper:", topper[0], f"({topper[1]:.2f}%)")
    print("Lowest scorer:", lowest[0], f"({lowest[1]:.2f}%)")
    print("Subject-wise averages:",
          tuple(round(total / n, 2) for total in subject_totals))
    print("Students passing all subjects:", passed_all)
    ranked = tuple(name for name, percentage in sorted(
        results, key=lambda item: item[1], reverse=True))
    print("Ranked student names:", ranked)
else:
    print("No student records entered.")
