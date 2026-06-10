def check(number1, number2):

    if ((number1 ^ number2) != 0):
        print("number are not equal")
    else:
        print("Both number are equal")

number1 = int(input("Enter first number ot campare :"))
number2 = int(input("Enter second number to campare :"))

check(number1, number2)