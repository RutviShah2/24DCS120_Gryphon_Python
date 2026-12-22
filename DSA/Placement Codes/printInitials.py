'''
Input: Rutvi Rajesh Shah
Output: R.R.Shah
'''

str=input('Enter a string: ')
text=str.split() #[rutvi,rajesh,shah] # split gives list 

answer=text[0][0]+'.'+text[1][0]+'.'+text[2]
print(answer)