num=int(input())

digits=len(str(num))
sum=0

for digit in str(num):
    sum=sum+int(digit)**digits

if(sum==num):
    print('Armstrong')
else:
    print('Not Armstrong')