# 1. claculate sum of numbers 
# numbers = [2, 4, 6, 8]
numbers = [2, 4, 6, 8]
total = 0
for i in numbers :
    total = total + i
print("sum: ",total)

# 2. claculate smallest number
# numbers = [12, 5, 30, 8, 20]
numbers = [12, 5, 30, 8, 20]
smallest = numbers[0]
for i in numbers :
    if i < smallest :
        smallest = i
print("smallest: ", smallest)

# 3. Count even numbers in a list
# numbers = [2, 5, 8, 11, 14]
numbers = [2, 5, 8, 11, 14]
even = 0
odd = 0

for i in numbers :
    if i % 2 == 0 :
        even += 1
    else :
        odd += 1

print("even count: ",even)
print("odd count: ",odd)

# 4. count positive aur negative numbers  in list
# numbers = [10, -5, 20, -8, 0, 15]
numbers = [10, -5, 20, -8, 0, 15]

positive = 0
negative = 0

for i in numbers:
    if i > 0:
        positive += 1
    elif i < 0:
        negative += 1

print("Positive count:", positive)
print("Negative count:", negative)

# 5. find the largest number
# numbers = [10, 25, 8, 40, 15, 25]
numbers = [10, 25, 8, 40, 15, 25]
largest = numbers[0]
for i in numbers :
    if i > largest :
        largest = i
print("largest: ", largest)

# 6. find the smallest number
# numbers = [10, 25, 8, 40, 15, 25]
numbers = [10, 25, 8, 40, 15, 25]
smallest = numbers[0]
for i in numbers :
    if i < smallest :
        smallest = i
print("smallest: ", smallest)

# 7. count the even number number
# numbers = [10, 25, 8, 40, 15, 25]
numbers = [10, 25, 8, 40, 15, 25]
count = 0 
for i in numbers :
    if i % 2 == 0 :
        count += 1
print("even numbers: ",count)

# 8. find teh total sum of list
# numbers = [10, 25, 8, 40, 15, 25]
numbers = [10, 25, 8, 40, 15, 25]
total = 0
for i in numbers :
    total = total + i
print("sum: ",total)

# 9. find the sum of odd number
# numbers = [10, 15, 20, 25, 30]
numbers = [10, 15, 20, 25, 30]
total = 0
for i in numbers :
    if i % 2 != 0 :
        total += i
print("sum is: ", total)

# 10. Find the sum of all numbers greater than 20 in this list
# numbers = [10, 15, 20, 25, 30]
numbers = [10, 15, 20, 25, 30]
total = 0
for i in numbers :
    if i > 20 :
        total += i
print("sum is: ", total)

# 10. Find the count of all numbers greater than 20 in this list
# numbers = [10, 15, 20, 25, 30]
numbers = [10, 15, 20, 25, 30]
count = 0
for i in numbers :
    if i > 20 :
        count += 1
print("count is: ", count)

# 11. Create a new list of even
# numbers = [10, 15, 20, 25, 30]
numbers = [10, 15, 20, 25, 30]
even = []
for i in numbers :
    if i % 2 == 0 :
        even.append(i)
print(even)

# 12. Create a new list of odd
# numbers = [10, 15, 20, 25, 30]
numbers = [10, 15, 20, 25, 30]
odd = []
for i in numbers :
    if i % 2 != 0 :
        odd.append(i)
print(odd)

# 13. only print postive number in list
# numbers = [10, -5, 20, -8, 0, 15]
numbers = [10, -5, 20, -8, 0, 15]
positive = []
for i in numbers :
    if i > 0 :
        positive.append(i)
print(positive)


