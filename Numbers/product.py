num=int(input("Enter a number"))
prod=1
while num>0:
    rem=num%10
    prod=prod*rem
    num=num//10
print("Product of digits:",prod)