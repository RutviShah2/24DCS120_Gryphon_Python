str=input("Enter a string: ")
reverse=''

for i in range(len(str)-1,-1,-1):
    reverse=reverse+str[i]

print(reverse)