nums=list(map(int, input("Enter array: ").split()))

n=len(nums)

total=n*(n+1)//2

actual=sum(nums)

missing=total-actual

print("Missing number:", missing)