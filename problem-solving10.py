#sum of the digits
num=int(input("Enter a number:"))
sum=0
while num>0:
    digit=num%10
    sum=sum+digit
    num=num//10
print("The sum of the digits is:",sum)
#Reverse of a number
num=int(input("Enter a number:"))
rev=0
while num>0:
    d=num%10
    rev=rev*10+d
    num=num//10
print("The reverse of the number is:",rev)
#Count the number of the digits
num=int(input("Enter a number:"))
count=0
while num>0:
    num=num//10
    count=count+1
print("The number of digits is:",count)
#check if the number is even or odd
num=int(input("Enter a number:"))
if num%2==0:
    print(num,"is even.")
else:
    print(num,"is odd.")
#check if the number is prime or not
num=int(input("Enter a number:"))
if num>1:
    for i in range(2,num):
        if num%i==0:
            print(num,"is not a prime number.")
            break
    else:
        print(num,"is prime number.")
else:
    print(num,"is not a prime number.")
#factorial of a number
num=int(input("Enter a number:"))
fact=1
if num<0:
    print("factorial does't exist for negative no.")
elif num==0:
    print("The factorial of 0 is 1.")
else:
    for i in range(1,num+1):
        fact=fact*i
    print("The factorial of number is",fact)
#Find factors of number
number=int(input("Enter a number:"))
print("The factors of the number are:")
for i in range(1,number+1):
    if number%i==0:
        print(i)
#palindrome number
num=int(input("Enter a number:"))
rev=0
temp=num
while temp>0:
    d=temp%10
    rev=rev*10+d
    temp=temp//10
if num==rev:
    print(num,"is a palindrome")
else:
    print(num,"is not palindrome")
#Armstrong number
num=int(input("Enter a number:"))
sum=0
temp=num
while temp>0:
    d=temp%10
    sum=sum+d**3
    temp=temp//10
if num==sum:
    print(num,"is an armstrong number.")
else:
    print(num,"is not an armstrong number.")
#GCD of two numbers
num1=int(input("Enter first number"))
num2=int(input("Enter second number"))
while num2:
    num1,num2=num2,num1%num2
print("The GCD of the two numbers is:",num1)

