# Program to find the student with the highest marks

students = {
    "Mohit": 98,
    "Anshika": 93,
    "Lonkesh": 95,
    "Bhomkesh": 92,
    "Somesh": 90
}

highest = max(students, key=students.get)

print("Student with highest marks:", highest)
print("Highest marks:", students[highest])