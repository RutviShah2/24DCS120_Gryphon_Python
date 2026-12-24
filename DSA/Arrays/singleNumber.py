nums=list(map(int, input("Enter array elements: ").split()))

ans=0

for num in nums:
    ans=ans^num

print("Single number:", ans)