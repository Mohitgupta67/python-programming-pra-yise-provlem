# wap to read a text file and print how many time a word appear in it.
count = 0
with open("bhang.txt" , "r") as f:
     data = f.read()
     words = data.split()

     for i in words:
        if i == "Ramesh":
            count = count + 1

print(count)