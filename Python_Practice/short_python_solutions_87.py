# 87 Simple Python Practice Problems
# Run each numbered section separately. Inputs are kept simple for beginners.

# 1. Oldest of 3 ages
a, b, c = map(int, input("Enter 3 ages: ").split())
print(max(a, b, c))

# 2. Celsius to Fahrenheit
c = float(input("Celsius: "))
print(c * 9/5 + 32)

# 3. Swap 2 numbers
a, b = map(int, input("Enter 2 numbers: ").split())
a, b = b, a
print(a, b)

# 4. Sum of digits of a 3-digit number
n = int(input("3-digit number: "))
print(n // 100 + n // 10 % 10 + n % 10)

# 5. Reverse 4-digit number and check
n = input("4-digit number: ")
r = n[::-1]
print(r, "Palindrome" if n == r else "Not palindrome")

# 6. Odd or even
n = int(input())
print("Even" if n % 2 == 0 else "Odd")

# 7. Leap year
y = int(input("Year: "))
print("Leap year" if y % 400 == 0 or (y % 4 == 0 and y % 100 != 0) else "Not leap year")

# 8. Euclidean distance between (x1,y1) and (x2,y2)
import math
x1, y1, x2, y2 = map(float, input("Enter x1 y1 x2 y2: ").split())
print(math.sqrt((x2-x1)**2 + (y2-y1)**2))

# 9. Can 3 angles form a triangle?
a, b, c = map(int, input("Enter 3 angles: ").split())
print("Triangle" if a > 0 and b > 0 and c > 0 and a+b+c == 180 else "Not triangle")

# 10. Profit or loss
cp, sp = map(float, input("Cost price and selling price: ").split())
print("Profit" if sp > cp else "Loss" if sp < cp else "No profit no loss")

# 11. Simple interest
p, r, t = map(float, input("Principal rate time: ").split())
print(p*r*t/100)

# 12. Cylinder volume and milk cost (1 litre = 1000 cm^3; Rs 40/litre)
radius, height = map(float, input("Radius and height in cm: ").split())
litres = math.pi * radius**2 * height / 1000
print("Volume litres:", litres, "Cost Rs:", litres*40)

# 13. Divisible by both 3 and 6
n = int(input())
print(n % 3 == 0 and n % 6 == 0)

# 14. Angle between hour and minute hands (input hour and minutes)
h, m = map(int, input("Hour and minute: ").split())
angle = abs(30*(h % 12) - 5.5*m)
print(min(angle, 360-angle))

# 15. Overlapping rectangles: each rectangle (x1,y1,x2,y2)
a1,b1,a2,b2 = map(int, input("Rectangle 1: ").split())
c1,d1,c2,d2 = map(int, input("Rectangle 2: ").split())
print(a1 < c2 and c1 < a2 and b1 < d2 and d1 < b2)

# 16. Weather from temperature and humidity
t, h = map(float, input("Temperature and humidity: ").split())
print("Hot and Humid" if t >= 30 and h >= 90 else
      "Hot" if t >= 30 else "Cool and Humid" if h >= 90 else "Cool")

# 17. Sum of squares of 3 digits
n = input("Enter 3 digits: ")
print(sum(int(d)**2 for d in n))

# 18. Armstrong number
n = input("Number: ")
print("Armstrong" if sum(int(d)**len(n) for d in n) == int(n) else "Not Armstrong")

# 19. 4-digit narcissistic number (same Armstrong definition)
n = input("4-digit number: ")
print(sum(int(d)**4 for d in n) == int(n))

# 20. In-hand salary (HRA/DA added; PF and tax deducted; salary in rupees/year)
s = float(input("Annual basic salary: "))
gross = s * 1.15
pf = s * 0.03
tax = 0 if s <= 100000 else s*0.10 if s <= 1000000 else s*0.20 if s <= 2000000 else s*0.30
print("In-hand annual:", gross-pf-tax, "Monthly:", (gross-pf-tax)/12)

# 21. Menu: cm to ft, km to miles, USD to INR (example rate; update as needed)
while True:
    ch = input("1.cm-ft 2.km-miles 3.USD-INR 4.exit: ")
    if ch == "4": break
    x = float(input("Value: "))
    print(x/30.48 if ch == "1" else x*0.621371 if ch == "2" else x*83 if ch == "3" else "Invalid")

# 22. Number of dogs and chickens from heads and legs
heads, legs = map(int, input("Heads and legs: ").split())
dogs = (legs - 2*heads)//2
chickens = heads - dogs
print("Dogs:", dogs, "Chickens:", chickens)

# 23. Swap numbers
a, b = input("Enter 2 values: ").split()
print(b, a)

# 24. Sum of first n natural numbers
n = int(input())
print(n*(n+1)//2)

# 25. Multiply without * operator
a, b = map(int, input("Enter 2 integers: ").split())
result = 0
for _ in range(abs(b)): result += a
print(-result if b < 0 else result)

# 26. Factorial using loop
n = int(input())
f = 1
for i in range(1, n+1): f *= i
print(f)

# 27. First 25 odd numbers
print(*range(1, 50, 2))

# 28. Prime check
n = int(input())
print("Prime" if n > 1 and all(n%i for i in range(2, int(n**0.5)+1)) else "Not prime")

# 29. Armstrong numbers from 100 to 1000
for n in range(100, 1001):
    if sum(int(d)**len(str(n)) for d in str(n)) == n: print(n)

# 30. Population each of previous 10 years (reverse from current 10000)
p = 10000
for year in range(10, 0, -1):
    print(year, "year -", round(p))
    p /= 1.1

# 31. All unique permutations of 1,2,3,4
from itertools import permutations
for p in permutations([1,2,3,4]): print(p)

# 32. HCF / GCD
import math
a, b = map(int, input().split())
print(math.gcd(a, b))

# 33. LCM
a, b = map(int, input().split())
print(abs(a*b)//math.gcd(a,b) if a and b else 0)

# 34. First 25 prime numbers
n, count = 2, 0
while count < 25:
    if all(n%i for i in range(2, int(n**0.5)+1)):
        print(n, end=" "); count += 1
    n += 1

# 35. First 20 Fibonacci numbers
a, b = 0, 1
for _ in range(20): print(a, end=" "); a, b = b, a+b

# 36. Compound interest
p, r, t = map(float, input("Principal rate(%) time(years): ").split())
print("CI:", p*(1+r/100)**t-p)

# 37. n + nn + nnn
n = input("Single digit n: ")
print(int(n)+int(n*2)+int(n*3))

# 38. Number of digits
n = input("Number: ").strip().lstrip("-")
print(len(n))

# 39. Factors
n = int(input())
print([i for i in range(1, abs(n)+1) if n % i == 0])

# 40. Reverse any number
n = input("Number: ")
print(n[::-1])

# 41. Increasing star pattern
for i in range(1, 6): print("*"*i)

# 42. Star pattern 1,2,3,2,1
for i in [1,2,3,2,1]: print("*"*i)

# 43. Centered pyramid
for i in range(1, 6): print(" "*(5-i) + "*"*(2*i-1))

# 44. Number palindrome pyramid
for i in range(1, 6): print("".join(map(str, range(1,i+1))) + "".join(map(str, range(i-1,0,-1))))

# 45. Continuous number triangle
n = 1
for i in range(1, 5):
    for _ in range(i): print(n, end=" "); n += 1
    print()

# 46. Sum 1/1! + 2/2! + ... + n/n!
import math
n = int(input())
print(sum(i/math.factorial(i) for i in range(1,n+1)))

# 47. Series 1 + x^2/2 + x^3/3 + ... + x^n/n
x, n = float(input("x: ")), int(input("n: "))
print(1 + sum(x**i/i for i in range(2,n+1)))

# 48. First 7 terms of ln(x) series from the worksheet
x = float(input("x (>0): "))
z = (x-1)/x
print(sum(z**i/i for i in range(1,8)))

# 49. Read numbers until 0; print sum and average
total = count = 0
while True:
    n = float(input("Number (0 to stop): "))
    if n == 0: break
    total += n; count += 1
print("Sum:", total, "Average:", total/count if count else 0)

# 50. Simplify fraction
from math import gcd
a, b = map(int, input("Numerator denominator: ").split())
g = gcd(a,b)
print(a//g, "/", b//g)

# 51. String length without len()
s = input()
count = 0
for _ in s: count += 1
print(count)

# 52. Email username
email = input("Email: ")
print(email.split("@")[0])

# 53. Character frequency
s, ch = input("String: "), input("Character: ")
print(s.count(ch))

# 54. Index of character (first occurrence)
s, ch = input("String: "), input("Character: ")
print(s.find(ch))

# 55. Count vowels
s = input().lower()
print(sum(ch in "aeiou" for ch in s))

# 56. Remove a particular character
s, ch = input("String: "), input("Character to remove: ")
print(s.replace(ch, ""))

# 57. String palindrome
s = input()
print("Palindrome" if s == s[::-1] else "Not palindrome")

# 58. Remove duplicates from list, preserving order
a = list(map(int, input("List numbers: ").split()))
print(list(dict.fromkeys(a)))

# 59. Title case without title()
s = input()
print(" ".join(w[0].upper()+w[1:].lower() if w else "" for w in s.split()))

# 60. Maximum in list without max()
a = list(map(int, input().split()))
m = a[0]
for x in a:
    if x > m: m = x
print(m)

# 61. Reverse a list
a = input().split()
print(a[::-1])

# 62. Search number in list
a = list(map(int, input("List: ").split()))
x = int(input("Search: "))
print("Found" if x in a else "Not found")

# 63. Square each list item
a = list(map(int, input().split()))
print([x*x for x in a])

# 64. Reverse word order
print(" ".join(input().split()[::-1]))

# 65. Count words
print(len(input().split()))

# 66. Check ascending order
a = list(map(int, input().split()))
print(a == sorted(a))

# 67. Separate odd and even lists
a = list(map(int, input().split()))
print([x for x in a if x%2], [x for x in a if x%2==0])

# 68. Merge lists without +
a, b = input("List 1: ").split(), input("List 2: ").split()
a.extend(b)
print(a)

# 69. Replace item in list
a = input("List: ").split()
old, new = input("Old and new: ").split()
print([new if x == old else x for x in a])

# 70. Convert 2D list to 1D list
a = [[1,2],[3,4],[5,6]]
print([x for row in a for x in row])

# 71. Union and intersection of lists
a, b = set(input("List 1: ").split()), set(input("List 2: ").split())
print("Union:", a|b, "Intersection:", a&b)

# 72. Maximum item of each matrix row
matrix = [[1,2,3],[4,5,6],[7,8,9]]
for row in matrix: print(max(row))

# 73. Integer to string
n = int(input())
print(str(n))

# 74. Shape of matrix
matrix = [[1,2,3],[4,5,6]]
print(len(matrix), "x", len(matrix[0]))

# 75. Check if matrix multiplication is possible
A, B = [[1,2,3],[4,5,6]], [[1,2],[3,4],[5,6]]
print(len(A[0]) == len(B))

# 76. Matrix multiplication (A columns must equal B rows)
A, B = [[1,2,3],[4,5,6]], [[1,2],[3,4],[5,6]]
if len(A[0]) == len(B):
    C = [[sum(A[i][k]*B[k][j] for k in range(len(B)))
          for j in range(len(B[0]))] for i in range(len(A))]
    print(C)
else: print("Not possible")

# 77. Sort list without built-in sort()
a = list(map(int, input().split()))
for i in range(len(a)):
    for j in range(i+1, len(a)):
        if a[i] > a[j]: a[i], a[j] = a[j], a[i]
print(a)

# 78. Most frequent word in song/text
from collections import Counter
words = input("Lyrics/text: ").lower().split()
print(Counter(words).most_common(1))

# 79. Dictionary: numbers 1..10 mapped to squares
print({i:i*i for i in range(1,11)})

# 80. Merge two dictionaries
d1, d2 = {"a":1}, {"b":2}
print({**d1, **d2})

# 81. Swap values for minimum and maximum keys
d = {"a":1, "b":2, "c":3}
keys = list(d)
lo = min(keys, key=d.get); hi = max(keys, key=d.get)
d[lo], d[hi] = d[hi], d[lo]
print(d)

# 82. Histogram dictionary; bins by user-selected size
nums = list(map(int, input("Numbers: ").split()))
size = int(input("Bin size: "))
hist = {}
for n in nums:
    start = (n//size)*size
    hist[start] = hist.get(start, 0)+1
print(hist)

# 83. Count uppercase and lowercase
def count_case(s):
    return {"upper":sum(c.isupper() for c in s),
            "lower":sum(c.islower() for c in s)}
print(count_case(input()))

# 84. Bag of words: simple word-count vectors
texts = input("Enter sentences separated by |: ").lower().split("|")
vocab = sorted(set(" ".join(texts).split()))
vectors = [[text.split().count(word) for word in vocab] for text in texts]
print("Vocabulary:", vocab, "Vectors:", vectors)

# 85. Dummy registration/login menu
users = {}
while True:
    ch = input("1.Register 2.Login 3.Exit: ")
    if ch == "1":
        u, p = input("Username password: ").split()
        users[u] = p
        print("Registered")
    elif ch == "2":
        u, p = input("Username password: ").split()
        print("Login successful" if users.get(u) == p else "Invalid")
    else: break

# 86. Nearest neighbor to point (list of (x,y) coordinates)
points = [(1,2),(4,5),(2,3)]
x, y = map(float, input("Point x y: ").split())
print(min(points, key=lambda p: (p[0]-x)**2+(p[1]-y)**2))

# 87. Factorial using recursion (no loop)
def factorial(n):
    return 1 if n <= 1 else n*factorial(n-1)
print(factorial(int(input("Number: "))))
