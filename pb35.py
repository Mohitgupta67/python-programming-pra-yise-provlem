# wap to read the each line from the file and print it with line number.

with open("bhang.txt" , "r")  as f:
      for i , line in enumerate(f , start= 1):
            print("Line no." , i , ":" , line)