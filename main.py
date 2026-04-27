try:
    num1, num2 = eval(input("Enter 2 numbers which are separated by a comma:"))
    result = num1 / num2
    print("Result is:", result)
# using multiple exception block for different type of error

except ZeroDivisionError:
    print("Divison by 0 is an error!!!!")

except SyntaxError:
    print("The comma is missing, type it like this: 1, 2")      

except:
    print("Wrong input by user!!")

else:
    print("No exceptions")

finally:
    print("This will execute no matter what!!!")    