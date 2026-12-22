s=input("Enter string: ")

v=0
c=0

for i in s.lower():
    if i.isalpha():
        if i in "aeiou":
            v += 1
        else:
            c += 1

print("Vowels:", v)
print("Consonants:", c)
