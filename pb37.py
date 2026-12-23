# wap to merge two dictonary.

student = {
    "mohit" : 99,
    "Gupta" : 98,
}
rsult = {
    "hello" : "world",
    "ji" : "ha",
}

merg = {}

for i , j in student.items():
    merg[i] = j
    for k , l in rsult.items():
        merg[k] = l

print(merg)