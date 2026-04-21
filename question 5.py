number=float(input("enter a number:"))
def check_number(number):
    if number % 2==0:
        print("the number is even")
    elif number % 2==1:
        print("the number is odd")
    else:
        print("invalid input")