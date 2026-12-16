try:
    a=int(input("Enter numerator: "))
    b=int(input("Enter denominator: "))
    c=a/b
    print(c)

except ZeroDivisionError: 
    print("Denominator cannot be zero")

else:
    print("Division operation successful")

finally:
    print("It always executes")