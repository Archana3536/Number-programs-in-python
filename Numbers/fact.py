num=int(input("Enter any number to find factorial"))
fact=1
for i in range(num,0,-1):
    fact=fact*i
print(f"Factorial of{num}is{fact}")