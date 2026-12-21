number=int(input())
temp=number
reverse=0

while(number!=0):
    reverse=reverse*10+number%10
    number=number//10

if(temp==reverse):
    print('Palindrome',end='')
else:
    print('Not Palindrome',end='')