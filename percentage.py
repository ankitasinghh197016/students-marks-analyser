
name=input("Enter student name: ")
num_subjects = int(input("Enter number of subjects: "))
total_marks = 0
for i in range(num_subjects):
    marks = float(input(f"Enter marks for subject {i+1}: "))
    total_marks += marks
percentage = (total_marks / (100 * num_subjects)) * 100

print("\n---Student Result---")
print("Student name: ", name)
print("Percentage: ", round(percentage,2))