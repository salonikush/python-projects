# 1. Check whether a number is positive or negative.
n = int(input("enter a number: "))
if n > 0 :
    print("it is positive")
else: 
    print("it is negative")

# 2. Check even or odd.
n = int(input("enter a number: "))
if n % 2 == 0 :
    print("it is even")
else :
    print("it is odd")

# 3. Find the largest of three numbers.
a = int(input("enter a 1 st number: "))
b = int(input("enter a 2 nd number: "))
c = int(input("enter a 3 rd number: "))
if a > b and a > c :
    print(f"it is largest{a}")
elif b > c and b > a :
    print(f"it is largest{b}")
else :
    print(f"it is largest {c}")

# 4. Calculate student percentage.
n = float(input("enter a percentage"))
if n >= 80 :
    print("very good")
elif n >= 70 :
    print("keep it up")
elif n >= 50:
    print("good")
else :
    print("keep going")

# 5. Check whether a person is eligible to vote.
n = int(input("enter your age: "))
if n >= 18 :
    print("you are eligible to vote")
else :
    print("you are not eligible to vote")

# 6. Print numbers from 1 to 100.
for i in range(1, 101, 1):
    print(i)

# 7. Print multiplication tables.
n = int(input("enter a number:"))
for i in range(1, 11):
    print(n, "x", i, "=", n*1)

# 8. Calculate factorial.
n = int(input("enter a number:"))
fact = 1
for i in range(1, n+1):
    fact *= i
print(f"factorial of {n} is {fact}")

# 9. reverse a  number
n = int(input("enter a number:"))
for i in range(n, 0, n-1):
    print(n)

# 10. print number for 1 to 10 usinf for loop
for i in range(1, 11, 1):
    print(i)

# 11.  print number for 1 to 10 usinf while loop
i = 1
while i <= 10:
    print(i)
i = i + 1

# 12. sum number from 1 to 10 usinf while loop
i = 1
total = 0
while i <= 10 :
    i += 1
print(f"sum = ",{total})

# 13. multiplication number from 1 to 5 usinf while loop
i = 1
total = 0
while i <= 5 :
    total *= i
    i += 1
print(f"multiplication = ",{total})

# 14. print even number between 1 to 10 usinf for loop
for i in range(2, 11, 2):
    print(i)
 
# 15. print even number between 1 to 10 usinf while loop
i = 2
while i <= 10:
    print(i)
    i += 2

# 16. sum number from 1 to 10 usinf while loop of odd number
i = 1
total = 0
while i <= 10 :
    if i%2 != 0 :
        total += i
    i += 1
print("sum = ", total)
    
# 17. claculkate sum of even number between 1 to 20 using while loop
i = 2
total = 0
while i <= 20 :
    total += i
    i += 2
print("sum is : ", total)

# 18. claculkate sum of even number between 1 to 5 using while loop
i = 1
total = 0
while i <= 5 :
    total += i
    i += 1
print("sum is : ", total)

# 19. claculkate sum of even number between 1 to 10 using while loop
i = 2
total = 0
while i <= 5 :
    total += i
    i += 2
print("sum is : ", total)

# 20. claculkate sum of odd number between 1 to 10 using while loop
i = 1
total = 0
while i <= 10 :
    if n % 2 != 0:
       total += i
    i += 1
print("sum is : ", total)

# 21. Count even numbers from 1 to 10 using While Loop.
i = 1
count = 0
while i <= 10 :
    if n % 2 == 0 :
        count += 1
    i += 1
print("count of even number is: ",count)

# 22. Count odd numbers from 1 to 10 using While Loop.
i = 1
count = 0
while i <= 10 :
    if i % 2 != 0 :
        count += 1
    i += 1
print("count of odd number is: ",count)

# 23. print sum of number between 1 to 20 using while loop
i = 1
total = 0
while i <= 20 :
    total += i
    i += 1
print("sum is: ", total)

# 24.  print count of even number between 1 to 20 using while loop
i = 2
count = 0
while i <= 20 :
    if i % 2 == 0 :
        count += 1
    i += 2
print("count the number: ", count)
 
# 25. print sum of odd number between 1 to 20 using while loop
i = 1
total = 0
while i <= 20 :
    if i % 2 != 0 :
        total += i
    i += 1
print("sum of odd number is : ", total)

# 26. calculate sum of even number between 1 to 20
i = 2
total = 0
while i <= 20 :
    if i % 2 == 0 :
        total += i
    i += 2
print("sum is: ", total)

# 27. Count numbers divisible by 3 from 1 to 30.
i = 1
count = 0
while i <= 30 :
    if i % 3 == 0 :
        count += 1
    i += 1
print("count is: ",count)

# 28. Product of numbers from 1 to 10
i = 1
total = 1
while i <= 10 :
    total *= i
    i += 1
print("product of number: ", total)

# 29. Print all numbers from 1 to 20 that are divisible by both 2 and 3.
i = 1
while i <= 20 :
    if i % 2 == 0 and i % 3 == 0 :
        print(i)
    i += 1

# 30. Print numbers from 1 to 50 that are divisible by 5 but not by 10.
i = 1
while i <= 50 :
    if i % 5 == 0 and i % 10 != 0 :
        print(i)
    i += 1

# 31. Print the sum of numbers from 1 to 50 that are divisible by 5 but not by 10.
i = 1
total = 0
while i <= 50 :
    if i % 5 == 0 and i % 10 != 0 :
        total += i
    i += 1
print("sum is: ", total)

# 32. Count how many numbers from 1 to 100 are divisible by both 3 and 5.
i = 1
count = 0
while i <= 100 :
    if i % 3 == 0 and i % 5 == 0 :
        count += 1
    i += 1
print("count is: ", count)

