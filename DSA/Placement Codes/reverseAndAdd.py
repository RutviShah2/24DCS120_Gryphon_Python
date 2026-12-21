'''
Take a number and find sum of that number and its reverse
new_number = number + reverse of number
If that new number is palindrome, print it 
Else repeat the process
'''

number=(input('Enter a number: '))
number=int(number)

while(True):
    sum=number + int(str(number)[::-1])

    if(sum==int(str(sum)[::-1])):
        print(sum)
        break
    else:
        number=sum