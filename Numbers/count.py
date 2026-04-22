num=int(input("Enter  any number"))
count=0
sum=0
print(num)
while num>0:
    count+=1
    num//=10
print("No of digits:",count)