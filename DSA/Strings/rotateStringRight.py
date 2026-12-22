'''
Rotate the given string to right n times
'''

s = input("Enter a string: ")
n = int(input("Enter rotations: "))

for i in range(n):
    s=s[len(s)-1]+s[0:len(s)-1]

print(s)