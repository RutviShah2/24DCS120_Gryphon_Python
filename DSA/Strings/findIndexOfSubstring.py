'''
Return index where the character is first found
Input: hello    e
Output:1

Input: hello   ll
Output:2
'''

str1=input("Enter a string: ")
str2=input("Enter string to search: ")

found=-1
k=len(str2)

for i in range(len(str1)-k+1):
   if(str1[i:i+k]==str2):
      found=i
      break

print(found)