end=int(input("Enter the end"))
a=0
b=1
for i in range(end+1):
    c=a+b
    b=a
    print(a)
    a=c