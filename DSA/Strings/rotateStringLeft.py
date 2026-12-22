'''
Rotate the given string to left n times
'''

s = input("Enter a string: ")
n = int(input("Enter rotations: "))

for i in range(n):
    s=s[1:]+s[0]

print(s)