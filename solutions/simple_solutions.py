# QUESTION 1
print("#QUESTION NO 1")
age=[]
a=int(input("age of person 1:"))
b=int(input("age of person 2:"))
c=int(input("age of person 3:"))
age.append(a)
age.append(b)
age.append(c)
print("The Greatest age is ",max(age))

#Question 2
print("\n#QUESTION NO 2")
celsius=float(input("Enter temperature in Celsius:"))
fahrenheit=(celsius*9/5)+32
print("Temperature in Fahrenheit is:",fahrenheit)

#Question 3
print("\n#QUESTION NO 3")
a=int(input("Enter first number:"))
b=int(input("Enter second number:"))
print("Before Swapping")
print("a=",a,"b=",b)
print("After Swapping")
a,b=b,a
print("a=",a,"b=",b)

#Question 4
print("\n#QUESTION NO 4")
num=input("Enter a three-digit number:")
print("Sum of digits is:",sum(int(digit) for digit in num))

#Question 5
print("\n#QUESTION NO 5")
num=int(input("Enter a four-digit number:"))
a=num//1000
b=(num//100)%10
c=(num//10)%10
d=num%10
rd=d*1000+c*100+b*10+a
print("The reversed number is:",rd)

#Question 6
print("\n#QUESTION NO 6")
num=int(input("Enter a number:"))
if num%2==0:
    print(num,"is an even number")
else:
    print(num,"is an odd number")

#Question 7
print("\n#QUESTION NO 7")
year=int(input("Enter a year:"))
if year%400==0 or year%4==0:
    print(year,"is a leap year")
elif year%100==0:
    print(year,"is not a leap year")
else:
    print(year,"is not a leap year")

#Question 8
print("\n#QUESTION NO 8")
import math
x1=float(input("Enter x1 value:"))
y1=float(input("Enter y1 value:"))

x2=float(input("Enter x2 value:"))
y2=float(input("Enter y2 value:"))

ed=math.sqrt((x2-x1)**2+(y2-y1)**2)
print("The distance between the points is:",ed)

#Question 9
print("\n#QUESTION NO 9")
a=int(input("Enter first angle:"))
b=int(input("Enter second angle:"))
c=int(input("Enter third angle:"))
if a>0 and b>0 and c>0 and a+b+c==180:
    print("It can form a Triangle")
else:
    print("It cannot form a Triangle")

#Question 10
print("\n#QUESTION NO 10")
cp=float(input("Enter cost price:"))
sp=float(input("Enter selling price:"))
if sp>cp:
    print("There is a profit of",sp-cp)
elif cp>sp:
    print("There is a loss of",cp-sp)
else:
    print("There is no profit and no loss.")

#Question 11
print("\n#QUESTION NO 11")
principal=float(input("Enter principal amount:"))
rate=float(input("Enter rate of interest:"))
time=float(input("Enter time period:"))
simple_interest=(principal*rate*time)/100
print("The simple interest is:",simple_interest)

#Question 12
print("\n#QUESTION NO 12")
r=float(input("Enter radius of the cylinder:"))
h=float(input("Enter height of the cylinder:"))
volume=3.14*r*r*h
litres=volume/1000
cost=litres*40
print("The volume of the cylinder is:",volume)
print("Quantity of milk in litres is:",litres)
print("The cost of milk is:",cost)

#Question 13
print("\n#QUESTION NO 13")
n=int(input("Enter a number:"))
if n%3==0 and n%6==0:
    print(n,"is divisible by both 3 and 6")
else:
    print(n,"is not divisible by both 3 and 6")

#Question 14
print("\n#QUESTION NO 14")
h = int(input("Enter hours (1-12): "))
m = int(input("Enter minutes (0-59): "))
hour_angle = (h % 12) * 30 + m * 0.5
minute_angle = m * 6
angle = abs(hour_angle - minute_angle)
if angle > 180:
    angle = 360 - angle

print("Angle between hour and minute hands:", angle, "degrees")