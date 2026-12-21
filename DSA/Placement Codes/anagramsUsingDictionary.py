s1 = input("Enter first string: ")
s2 = input("Enter second string: ")

d1 = {}
d2 = {}

for ch in s1:
    if(ch in d1):
        d1[ch]+=1
    else:
        d1[ch]=1

for ch in s2:
    if(ch in d2):
        d2[ch]+=1
    else:
        d2[ch]=1

if(d1==d2):
    print("Anagrams")
else:
    print("Not Anagrams")