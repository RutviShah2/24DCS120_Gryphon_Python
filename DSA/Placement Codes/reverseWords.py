text = input("Enter a sentence: ")

words = text.split()[::-1]

print(' '.join(words))