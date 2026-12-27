#types of arguments
#POSITIONAL ARGUMENTS:
# VALUES PASS BY ITs POSTION  here a=5 and b=2
def add(a,b):  #a,b parameters
    print(a+b)
add(5,2)  #5,2 arguments

#keyword arguments
#values pass with its name
def sub(a,b):
    print(a-b)
sub(a=5,b=2)

#default arguments
def display(a,b=5):
    print(a,b)
    
display(4,3)
display(2)  #a=2 but there is no value for b so it will be b=5 by default

#variable length arguments
#when we dont know how many values will be there
def addition(*args):   #*args -accept multiple values 
    total = 0

    for i in args:
        total = total + i

    print("Total:", total)

addition(10, 20)
addition(10, 20, 30)
addition(10, 20, 30, 40)

#lambda function
#Lambda Function
#normal function                   #lambda function
#Uses def	                        Uses lambda
#Has a function name             	Anonymous function
#Multiple statements possible    	One expression
#Uses return explicitly	            Returns expression result automatically
""" labda function to calculate are of rectangle"""
length = int(input("Enter length: "))
breadth = int(input("Enter breadth: "))

area = lambda l, b: l * b

print("Area of Rectangle:", area(length, breadth))