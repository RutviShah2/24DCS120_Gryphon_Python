s1 = input("Enter first string: ")
s2 = input("Enter second string: ")

sorted_s1 = ''.join(sorted(s1))
sorted_s2 = ''.join(sorted(s2))

if (sorted_s1 == sorted_s2):
    print("Anagrams")
else:
    print("Not Anagrams")