start=int(input("Enter a starting number"))
end=int(input("Enter a ending number"))
for num in range(start,end+1):
    temp=num
    count=0
    while temp>0:
        count+=1
        temp=temp//10
    temp=num
    sum=0
    while temp>0:
        rem=temp%10
        sum=sum+(rem**count)
        temp=temp//10
    if(sum==num):
        print(num)