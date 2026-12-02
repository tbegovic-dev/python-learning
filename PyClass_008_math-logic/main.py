#Please write a function that will accept 2 number num1, num2 and then retun num1^num2 
#note! you are not allowed to use ** operator :)

def power(num1,num2):
    res = 1
    for x in range(num2):
        res = res * num1
    return res 


#Please make a function that will accept number of electricty units and will return toatl cost based 
#on following calcualtion 
# if units are below then it will cost 0.20$ each unit.
# but if units are between 200-400 
#then first 200 units will cost (0.20$) each units and the remaining units will be charged at 0.35$ 
#per units
#but if units are more then 400 then every unints below 200 is (0.20$) , next 200 ( will be  0.35$ / unit)
#and the remaing units will be charged at 0.55$ per unit.

def ecost(units):
    if units < 200:
        total = units * 0.20
    elif units >= 200 and units < 400:
        total = 200 * 0.20 + ( units - 200 ) * 0.35
    elif units >= 400:
        total = 200 * 0.20 + 200 * 0.35 + ( units - 400 ) * 0.55
    return total
    

#Please make a function that will ask the user to select 1) F. to C 2) from C to F.
# then after selection take user input and print the result.


def cf(temp):
    F = (temp * 1.8 ) + 32
    F = round(F,2)
    return F
    
def fc(temp):
    C = (temp - 32) * 5/9
    C = round(C,2)
    return C


#Please make a function taht will accept a numbe and then return factorial of that 
#number . 
# 4. = 1* 2 * 3 * 4 =R

def fact(num):
    res = 1
    for i in range(1, num + 1):
        res = i * res
    return res



def main():
    #num1 = int(input("Enter num1: "))
    #num2 = int(input("Enter num2: "))
    #res= power(num1,num2)
    #print(res)
    
    #units = int(input("Enter the ammount of units you are using: "))
    #total = ecost(units)
    #print(f"Your total is: {total}$")
    
    #print("Choose from convert options: ")
    #print("    [1] C --> F")
    #print("    [2] F --> C")
    #option = int(input("  >> "))
    #if option == 1:
    #    temp = int(input("Enter the temperature in celsius: "))
    #    res = cf(temp)
    #    print(f"{temp}°C = {res}°F")
    #elif option == 2:
    #    temp = int(input("Enter the temperature in farenhight: "))
    #    res = fc(temp)
    #    print(f"{temp}°F = {res}°C")
    #else:
    #    print("Choose from 1 or 2")
    
    num = int(input("Enter a num: "))
    res = fact(num)
    print(f"Factorial of {num} is {res}")

    
    
    
    

if __name__ == "__main__":
    main()