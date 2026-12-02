

#Please make a function that will acceopt a number as argument and then return cube (power 3)
#of that number.

def power3(num):
    res = num ** 3
    return res

#Please make a funtion that will accept the price of a  car and then retun road tax based on following
#if the price of a car is below 20000 then  tax will be 8% of the price
#if the price is between 20000-30000 then the tax will be 12% of the price 
#but if the price is more then 30000 then it will be 15% of the price.

def tax(car_price):
    if car_price < 20000:
        tax = ( car_price // 100 ) * 8
    elif car_price >= 20000 and car_price < 30000:
        tax = ( car_price // 100 ) * 12
    elif car_price >= 30000:
        tax = ( car_price // 100 ) * 15
    return tax


#Please make a funtion that will accept a 4 didgit number and then print all digits separatly
#in reverse pattern e.g. if 1234 is passed then it will print 4 3 2 1 .


def pattern(num):
    res1 = num % 10
    num = num // 10
    res2 = num % 10
    num = num // 10
    res3 = num % 10
    num = num // 10
    print(res1, res2, res3, num)
    # %
    # 456 % 10 = 6 
    # 45 % 10 = 5 
    
    # 11 / 2 =5.5
    # 11 // 2 = 5 
    
def pattern2(num):
    
    num_string = str(num)
    count = len(num_string)
    print("count: ",count)
    
    for x in range( count ):
        res = num % 10
        num = num // 10
        print(res, end ='')
    


def main():
    num = int(input("Enter a number: "))
    pattern2(num)
    
    # num = int(input("Enter a 4 digit number: "))
    # pattern(num)
    
    # print(result)
    # car_price = int(input("Enter your car price: "))
    # tax_res = tax(car_price)
    # print(tax_res)
    
    # num = int(input("Enter any number: "))
    # result = power3(num)
    # print(result)


if __name__ == "__main__":
    main()