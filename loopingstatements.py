#1. Print Numbers from 1 to n
n=5
for i in range(1,n+1):
 print(i,end=" ")

#2. Print Numbers from m to n
m=3
n=7
for i in range(m,n+1):
 print(i,end=" ")

#3. Print Numbers from n to 1 in Reverse
n=5
for i in range(5,0,-1):
 print(i,end=" ")

#4. Print Numbers from n to m in Reverse
n=10
m=6
for i in range(n,m-1,-1):
 print(i,end=" ")

#5. Sum of n Natural Numbers
n=5
sum=0
for i in range(1,n+1):
 sum+=i
print(sum)

#6. Factorial of a Number
n=5
fact=1
for i in range(1,n+1):
 fact*=i
print(fact)

#7. Sum of m to n Numbers
m=3
n=6
sum=0
for i in range(m,n+1):
 sum+=i
print(sum)

#8. Product of m to n Numbers
m=2
n=4
prod=1
for i in range(m,n+1):
 prod*=i
print(prod)

#9. Print Factors of a Number
n=6
for i in range(1,n+1):
    if n%i==0:
     print(i,end=" ")

#10. Count of Factors
n=6
count=0
for i in range(1,n+1):
 if n%i==0:
  count+=1
print(count)


#11. Prime Number Check
n=7
count=0
for i in range(1,n+1):
 if n % i == 0:
  count+=1
if count == 2:
 print("prime")
else:
 print("not prime")

# 12. Even Numbers from m to n
m=3
n=10
for i in range(m,n+1):
 if i % 2 == 0:
  print(i,end=" ")

#13. Odd Numbers from m to n
m=3
n=10
for i in range(m,n+1):
 if i % 2 == 1:
  print(i,end=" ")

#14. Count of Even and Odd Numbers
m=3
n=7
Even=0
Odd=0
for i in range(m,n+1):
  if i % 2 == 0:
    Even+=1
else:
    Odd+=1
print("Even=",Even)
print("Odd=",Odd)

#15. Reverse a String
n=input()
for i in n[::-1]:
  print(i,end="")
#16. Check for Palindrome String
n=input()
if n == n[::-1]:
  print("Palindrome")
else:
  print("not Palindrome")

#17. Sum of Digits
n=123
sum=0
while n > 0:
 digit = n % 10
 sum += digit
 n = n // 10
print(sum)

#18. Product of Digits
n=123
mul=1
while n > 0:
 digit = n % 10 
 mul*= digit 
 n = n // 10
print(mul)

#19. Armstrong Number Check
n = 153
temp = n
sum = 0
while n > 0:
 digit = n % 10 
sum += digit ** 3
n = n // 10
if sum == temp:
    print("Armstrong number")
else:
    print("Not Armstrong")

#20. Reverse a Number
n = 123
reverse = 0
while n > 0:
 digit = n % 10 
 reverse = reverse * 10 + digit
 n = n // 10
print(reverse)

#21. Palindrome Number Check
n = 121
reverse = 0
original=n

while n > 0:
 digit = n % 10 
 reverse = reverse * 10 + digit
 n = n // 10
if original == reverse:
    print("Palindrome")
else:
    print("Not Palindrome")

#22. Count Vowels in String
n="apple"
count=0
for i in n:
    if(i in "aeiouAEIOU"):
      count+=1
print(count)

#23. Count Consonants in String
n="apple"
count=0
for i in n:
    if(i not in "aeiouAEIOU"):
     count+=1
print(count)

#24. Count Vowels and Consonants
n="apple"
vowels=0
consonents=0
for i in n:
 if(i in "aeiouAEIOU"):
     vowels+=1
 else:
     consonents+=1
print("vowels=",vowels)
print("consonents=",consonents)

#25. Perfect Number Check
n=28
sum=0
for i in range(1,n):
    if n % i == 0:
     sum+=i
if sum == n:
    print("perfect number")
else:
    print("not perfect number")

#26. Neon Number Check
n=9
square = n*n
temp = square
sum = 0
while temp > 0:
     digit = temp % 10
     sum += digit
     temp = temp // 10

if sum == n:
    print("Neon number")
else:
    print("Neon number")

#27. Strong Number Check
n = 145
temp = n
sum = 0

while temp > 0:
    digit = temp % 10

    fact = 1
    for i in range(1, digit + 1):
     fact *= i

    sum += fact
    temp = temp // 10

if sum == n:
    print("Strong number")
else:
    print("Not Strong number")

#28. Harshad Number Check
n = 18
temp = n
sum = 0

while temp > 0:
    digit = temp % 10
    sum += digit
    temp = temp // 10

if n % sum == 0:
    print("Harshad number")
else:
    print("Not Harshad number")

#29. Fibonacci Series
n = 5
a = 0
b = 1
for i in range(n):
    print(a, end=" ")
    c = a + b
    a = b
    b = c