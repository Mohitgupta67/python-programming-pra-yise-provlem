# wap to count the number of lines , words and characters in a text files.
count = 0
words = 0
character = 0
with open("bhang.txt" , "r") as f:
    for i in f:
        count = count+1
        words += len(i.split())
        character += len(i)

print("the number of lines are" , count)
print("the number of words are" , words)
print("the number of character are" , character)