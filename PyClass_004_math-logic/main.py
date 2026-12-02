#Please make a function that will take 3 numbers from user and then print the largest number.


def function():
    num1 = int(input("Enter the first number: "))
    num2 = int(input("Enter the second number: "))
    num3 = int(input("Enter the third number: "))
    
    if num1 >= num2 and num1 >= num3:
        print("The largest number is:", num1)
        
    elif num2 >= num1 and num2 >= num3:
        print("The largest number is:", num2)
        
    elif num3 >= num1 and num3 >= num2:
        print("The largest number is:", num3)



# Please write a function that will prompt the user to enter the price of the car and then it will print
# the road tax

# if the cars price is below 20000 then the tax will be 8% of the price
# if the cars price is between 20000-40000 then the tax will be 12% of the price
# if the cars price is above 40000 then the tax will be 15% of the price

def function1():
    car_price = int(input("Enter the price of your car in POUNDS(£): "))
    
    if car_price <= 20000:
        print(f"Your road tax is: £{car_price * 0.08}")
        
    elif car_price > 20000 and car_price <= 40000:
        print(f"Your road tax is: £{car_price * 0.12}")
        
    elif car_price > 40000:
        print(f"Your road tax is: £{car_price * 0.15}")

def loopPractice():
    
    for x in range(10):
        print(x)