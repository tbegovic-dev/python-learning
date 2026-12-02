#that will ask the user to enter a year and then it will print if the given 
#year is leap or not. A leap year is multiple of 4 . e.g. 2016, 2020 , 2024 
'''
def greesting():
    print("***********************")
    print(" Hello Trif")
    print("_______________________")
'''  

#Please write a function price_calculator() that will ask the user to enter number of 
#electricity units consumed. and then print
# the total cost based on following price ranges.

# if units are below 200 then each unit will cost 0.23£ per unit ,
# if units are between  200-400 then each unit will cost 0.28£ per unit ,
# if units are above 400 then each unit will cost 0.35£ per unit ,
'''
def price_calculator():
    unit = int(input("Enter a number of electric units: "))
    
    if unit < 200:
        print("Your outcome is", unit * 0.23,"£")
    elif unit >= 200 and unit < 400:
        print("Your outcome is", unit * 0.28,"£")
    elif unit >= 400:
        print("Your outcome is", unit * 0.35,"£")


price_calculator()
'''
#Please make a function called vending_machine() it will ask the user to  select one of the following.
# 1) cold drink , 2) Chocolates 3) Snacks

