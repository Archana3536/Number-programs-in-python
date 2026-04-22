num=int(input("Enter any number"))
temp=num
count=0
sum=0
while temp>0:
    count+=1
    temp=temp//10
temp=num
while num>0:
        rem=num%10
        sum=sum+(rem**count)
        num//=10
if sum==temp:
      print("Armstrong number")
else:
      print("Not Armstrong")
    