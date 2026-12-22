# count the frequency of character in string using dictionary.

str1 = input("Enter the name")

freq = {}

for i in str1:
    if i in freq:
        freq[i] = freq[i] + 1
    else:
        freq[i] = 1
print(freq)