# printing the details of student with highest marks.
students = {
    "mohit gupta" : 99,
    "hanshik" : 94,
    "harshit" : 93,
    "shushrut" : 92, 
}
great = max(students.values())

for i , j in students.items():
    if j == great:
        print(i , j)