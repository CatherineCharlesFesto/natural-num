#Write a program to find the sum of natural numbers.

start=0
sum=1
whichterm=int(input("enter a natural number"))
while start<=whichterm:
    sum=sum+start
    start=start+1
    sum=sum
print("sum of all the natural numbers",sum)