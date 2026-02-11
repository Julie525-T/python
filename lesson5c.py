# def vote():
#     age=float(input("Enter your age"))
#     if age>=18:
#         print("You can vote")
#     else:
#         print("You are underage")
# vote()


print("......")

def even():
    for number in range(20,51):
        if number%2==0:
            print(number)
even()


def numbers():
    number=float(input("Enter number"))

    if number%5==0 and number%3==0:
        print("FizzBuzz")
    elif number%5==0:
            print("Fizz")
    elif number%3==0:
            print("Buzz")
    else:
         print("Not a suitable number")
numbers()
            




