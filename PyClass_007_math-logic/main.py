

#Please make a function that will accept 2 years and then print all the years whuch are 
#multiple of 3 and 5 in between those two ranges and then return the count of occurances of those 
#  years.

def year_range(y1,y2):
    count = 0
    for i in range(y1, y2 +1):
        if i % 5 == 0 and i % 3 == 0:
            print(i)
            count += 1
    return count
    
#PLease write a function that will accept three numbers and then print them in asscending order.

def three_num(n1,n2,n3):
    if n1 > n2 > n3:
        print(n1,n2,n3, sep='')
        
    elif n1 > n3 > n2:
        print(n1,n3,n2, sep='')
    
    elif n2 > n1 > n3:
        print(n2,n1,n3, sep='')
        
    elif n2 > n3 > n3:
        print(n2,n3,n1, sep='')
    
    elif n3 > n1 > n2:
        print(n3,n1,n2, sep='')
        
    elif n3 > n2 > n1:
        print(n3,n2,n1, sep='')




def main():
    n1 = int(input("Please enter first num: "))
    n2 = int(input("Please enter second num: "))
    n3 = int(input("Please enter third num: "))
    three_num(n1,n2,n3)
    
    #y1 = int(input("Please enter first year: "))
    #y2 = int(input("Please enter second year: "))
    #res = year_range(y1,y2)
    #print(res)




if __name__ == "__main__":
    main()