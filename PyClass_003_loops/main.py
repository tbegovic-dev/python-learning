
# Make a function that will take int input from user and make a function that prints all
# numbers until it and the numeber itself

def loop1():
    print("This will print all the numbers before it and itself")
    num = int(input("Enter a number: "))
    
    for x in range(num+1):
        print(x)

#Please make a function that will ask the user to enter a number and then print times table of that number.
#e.g. if user enter 5the output should be as follow.
#5 x 1 = 5
#5 x 2 = 10
#so on 
#5 x 10 =50

def timestable():
    print("--Times tables--")
    num = int(input("Choose the multiplier: "))
    num_range = int(input("Choose the range: "))
    
    for x in range(num_range + 1):
        print(num, "x", x, "=", num * x)

# please make a function that will accept a number AND print a factorial of that number

def factorial():
    num = int(input("Please enter a number: "))
    res = 1
    for i in range(1, num + 1):
        res = res * i
    print(f"Result: {res}")
    

# write a function that will ask the user to enter 2 numbers and then print num1 raised to the power of num2
# num1^num2

def power():
    num1 = int(input("Enter a number: "))
    num2 = int(input("Enter another number: "))
    res = 1
    for i in range(num2 + 1):
        res = num1 * res
    print("Result:", res)




# please make a function that will take 2 numbers from user and print all the nubers between those 2 ranges

# print the sum of all of those numbers

def numberrange():
    num1 = int(input("Enter a number: "))
    num2 = int(input("Enter another number: "))
    res = 0
    for x in range(num1, num2 + 1):
        print(x)
        #res = res + x
        res += x
    print(f"The sum of all of those numbers are {res}")


def numberrange1():
    num1 = int(input("Enter a number: "))
    num2 = int(input("Enter another number: "))
    
    for x in range(num1, num2 + 1):
        print(x)




def main():
    power()



if __name__ == "__main__":
    main()
    













