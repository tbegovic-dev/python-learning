# Please make a code that will take two years from user and then print all of the leap years bettween them
# leap year = times 4

def leap():
    num1 = int(input("Enter a year: "))
    num2 = int(input("Enter another year: "))
    
    print(f"All of leap years between these two years: {int((num1 - num2) / 4)}")
   
    
def leap1():
    num1 = int(input("Enter a year: "))
    num2 = int(input("Enter another year: "))
    
    print("The leap years between these two years are: ")
    
    for i in range(num1 ,num2):
        if i % 4 == 0:
            print(i)




#Please write a function that will accept 2 number and then print num1 ^ num2


def power():
    num1 = int(input("Enter a num: "))
    num2 = int(input("Enter its exponent: "))
    
    res = 1
    
    for i in range(num2):
        # res = num1 * res
        res *= num1
    print(f"{num1}^{num2}={res}")
    
    return res
    
# Please make a function maxof3 that will accept 3 nums from user and return the largest one

def maxof3():
    num1 = int(input("Enter 1st num: "))
    num2 = int(input("Enter 2nd num: "))
    num3 = int(input("Enter 3rd num: "))
    
    if num1 > num2 and num1 >= num3:
        print(f"num1({num1}) is the largest number")
        return num1
    elif num2 > num1 and num2 >= num3:
        print(f"num2({num2}) is the largest number")
        return num2
    elif num3 > num1 and num3 >= num2:
        print(f"num3({num3}) is the largest number")
        return num3
    
def test(name,age):
    print("welcome ",name)
    print ("He is ",age)


# Please make a function that will accept two numbers as parameters and will return the sum of those nums
def summ(num1, num2):
    result = num1 +num2
    return result


def main():
    num1 = int(input("Enter 1st num: "))
    num2 = int(input("Enter 2nd num: "))
    
    result =summ(num1, num2)
    print(f"{num1}+{num2}={result}")
    
    
    #test("Hammas" ,27)
    #test("Joe", 50)
    #nameV = "kim"
    #age =50
    #test(nameV, age)
    
    #result = maxof3()
    #print("The largest number is = ",result )

if __name__ == "__main__":
    main()





