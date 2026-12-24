nums=list(map(int, input("Enter array: ").split()))
k=int(input("Enter k: "))

n=len(nums)
k=k % n

nums.reverse()
nums[:k]=reversed(nums[:k])
nums[k:]=reversed(nums[k:])

print(nums)