num=int(input("Enter  any number"))
min=9
print(num)
while num>0:
    rem=num%10
    if rem<min:
        min=rem
    num=num//10
print(min)