#Starting print
print("In this program I have reversed a string using for loop.")

#Taking input
string = str(input("Enter a string: "))
string2 = ('')

for i in string:
    string2 = i + string2
print("The original string is", string)
print("The reversed string is", string2)