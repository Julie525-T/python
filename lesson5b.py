# Functions wirh parameters

def greet(name):
    print("Hi",name, "Welcome to Modcom")






greet("Jules")
greet("Wesley")
greet("Hudson")
greet("Roman")
greet("Emma")
greet("Serena")


print(".............")

def add(numb1, numb2,):
    sum=numb1+numb2
    print("The sum is",sum)

add(6,5)
add(70,30)
add(50,70)

# Function for subtraction

def subtract(numb1,numb2):
    difference=numb1-numb2
    print("The difference is",difference)
subtract(80,20)

# Function for multiplication

def multiply(numb1,numb2):
    product=numb1*numb2
    print("The product is",product)
multiply(80,20)

# function for division

def divide(numb1,numb2):
    quotient=numb1/numb2
    print("The quotient is",quotient)
divide(100,10)

    # Function for modulus

def modulus(numb1,numb2):
    modulus=numb1%numb2
    print("The modulus is",modulus)
modulus(50,20)

# Function for floor division


def floorDivision(numb1,numb2):
    floorDivision=numb1//numb2
    print("The floor division is",floorDivision)
floorDivision(6000,7)

print("......")

# Function for simple intrest

def simpleIntrest(time,principle):
    simpleIntrest=0.01*time*principle
    print("The simple intrest is",simpleIntrest)
simpleIntrest(time=5,principle=15000)

print(".....")

# Function for area of trioangle


def area_of_triangle(base,height):
    area=0.5*base*height
    print("The area of the traingle is",area)
area_of_triangle(base=20,height=10)

# Function for area of square

def area_of_square(side):
    area=side*side
    print("The area of the square is",area)
area_of_square(20)

# Function for area of circle

def area_of_circle(radius):
    area=22/7*radius*radius
    print("The area of the circle is",area)
area_of_circle(radius=28)

# Function for calculating BMI

def bmi(weight,height):
    bmi=weight/(height*height)
    print("Your BMI is",bmi)
bmi(weight=58,height=20)
