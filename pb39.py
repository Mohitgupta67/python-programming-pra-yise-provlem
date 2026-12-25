import csv

with open("student.csv" , "w" , newline="") as f:
    w = csv.writer(f)
    w.writerow(["name" , "marks"])
    w.writerows([["xyz , 99"] , ["abc" , 95]])

with open("student.csv" , "r" , newline="") as f:
    for row in csv.reader(f):
        print(row)