"""# 1. create a function using default parameters
def student(name="saloni"):
    print("my name is", name)
student()

# 2. create a function using Multiple default parameters
def details(name="saloni", age=18):
    print(name,age)
details()

# 3. create a function using Keyword Arguments
def introduce(name,city,age):
    print(name,city,age)
introduce(name="saloni", city="mumbai", age=18)

# 4. find the square using lambda function 
square = lambda x : x * x
print(square(6))

# 4. add the number using lambda function 
add = lambda a , b : a + b
print(add(4, 23))

# 4. find the even and odd using lambda function 
check = lambda x : "even" if x % 2 == 0 else "odd"
print(check(9))

# 5. Write a recursive function to calculate the factorial of 5.
def factorial(n) :
    if n == 1:
        return 1
    return n * factorial(n-1)
print(factorial(5))
"""