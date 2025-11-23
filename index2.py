#reversing a string 
string = input("Please enter a word: ")
string2 = (' ')

#loop for printing reverse

for i in string: 
    string2 = i + string2

print("\n The original word(String): ", string)
print("\n The reversed word is: ", string2)
