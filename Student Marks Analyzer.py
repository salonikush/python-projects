marks = [75, 80, 45, 90, 35]
total = 0
for i in marks:
    total += i
print(total)
average = total / len(marks)
print("Average: ", average)
largest = marks[0]
for i in marks :
    if i > largest :
        largest = i
print("largest: ", largest)
smallest = marks[0]
for i in marks :
    if i < smallest :
        smallest = i
print("smallest: ", smallest)
for i in marks :
    if i >= 40 :
        print("pass")
    else :
        print("fail")
pass_count = 0
fail_count = 0
for i in marks :
    if i >= 40 :
        pass_count += 1
    else :
        fail_count += 1
print("pass student:", pass_count)
print("fail student:", fail_count)
for i in marks :
    if i >= 90 :
        print("grade A")
    elif i >= 75 and i <= 89 :
        print("grade B")
    elif i >= 60 and i <= 74 :
        print("grade C")
    elif i >= 40 and i <= 59 :
        print("grade d")
    else :
        print("fail")
a_count = 0
b_count = 0
c_count = 0
d_count = 0
fail_count = 0
for i in marks :
    if i >= 90:
        a_count += 1
    elif i >= 75 and i <= 89 :
            b_count += 1
    elif i >= 60 and i <= 74 :
            c_count += 1
    elif i >= 40 and i <= 59 :
            d_count += 1
    else :
        fail_count += 1
print("Grade A:", a_count)
print("Grade B:", b_count)
print("Grade C:", c_count)
print("Grade D:", d_count)
print("Fail:", fail_count)
         