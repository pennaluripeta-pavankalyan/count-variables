#Print all numbers from 1 to 100 using a while loop
a=1
while a<=100:
    print(a)
    a+=1


#Simulate a fan regulator by printing the numbers from 1 to 5 and then back to 1 using a while loop
a=1
while a<=5:
    print(a)
    a+=1
a=5
while a>0:
    print(a)
    a-=1

#Print all even numbers from 1 to 100 using a while loop
a=1
while a<=100:
    if a&1==0:
        print(a)
    a+=1
#Print all odd numbers from 1 to 100 using a while loop
a=1
while a<=100:
    if a&1:
        print(a)
    a+=1

#Write a program to find the sum of numbers from 1 to n (where n is a user-inputted number) using a while loop
n=int(input("enter a number: "))
a=1
sum=0
while a<=n:
    sum=sum+a
    a+=1
print(f'sum of numbers {sum}')

#Calculate the factorial of a given number using a while loop
n=int(input("enter a number: "))
fact=1
while n>0:
    fact*=n
    n-=1
print(fact)


#Reverse a given number using a while loop
n=375
rev=0
while n>0:
    rem=n%10
    rev=rev*10+rem
    n//=10
print(rev)


#Check whether a given number is a palindrome or not using a while loop
n=1441
temp=n
pal=0
while n>0:
    rem=n%10
    pal=pal*10+rem
    n=n//10
if temp==pal:
    print("palindrome number")
else:
    print("not palindrome")

#Count the number of digits in a given number using a while loop
n=14653
count=0
while n>0:
    rem=n%10
    count+=1
    n=n//10
print(count)

#Find the sum of the digits of a given number in Python using a while loop
n=5463
sum=0
while n>0:
    rem=n%10
    sum=sum+rem
    n=n//10
print(sum)