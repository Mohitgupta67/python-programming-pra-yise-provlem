# wap to creat a file and write a five line in it and display it on screen.

with open("bhang.txt" , "w") as f:
   f.write("you are the best\n")
   f.write("you can do anything\n")
   f.write("you are the bestest\n")
   f.write("every topper is once a failure\n")
   f.write("every great man once a learner\n")

with open("bhang.txt" , "r") as f:
    m =   f.read()

print(m)