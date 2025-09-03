
num1=int(input("Enter any number.  "))
num2=int(input("Enter any number.  "))

operator=input("Type 1 for Addition,2 for Subtraction,3 for Multiplication and 4 for Division. ")

def add(num3,num4):
    print(num3,"+",num4,"=",num3+num4)

def sub(num3,num4):
    print(num3,"-",num4,"=",num3-num4)

def multiply(num3,num4):
    print(num3,"x",num4,"=",num3*num4)

def divide(num3,num4):
    print(num3,"÷",num4,"=",num3/num4)

if operator=="1":
    add(num1,num2)

elif operator=="2":
    sub(num1,num2)

elif operator=="3":
    multiply(num1,num2)

elif operator=="4":
    divide(num1,num2)

else:
    print("Choose the right option.")
