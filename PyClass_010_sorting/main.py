
#Please make a function taht will ask the user to enter 2 numbers then print a matrix of given dimensions


def diagram1(yax,xax,char):
    for i in range(yax):
        for i in range(xax):
            print(char, end = ' ')
        print("")


def diagram1():
    
    for y in range(6):
        for x in range (5):
            print(" # ", end = " ")
            
        print("") # just for line break


def triangle1():
    for y in range(6):
        for x in range (y):
            print(" # ", end = " ")
            
        print("") # just for line break

#please make some requied changes in the following code , So that it will print how many # , its printing.



def triangle2(height):
    res = 0
    for i in range(height + 1):
        for x in range(i):
            print(" # ", end = " ")
            res += 1
        print("")
    print(res)
    

def triangle3(height):
    res = height + 1
    for i in range(res):
        res -= 1
        print("")
        for x in range(res):
            print(" # ", end = " ")


#HOMEWORK

 #  
 #   #  
 #   #   #  
 #   #   #   #  
 #   #   #   #   #  
 #   #   #   #  
 #   #   #  
 #   #  
 #

def triangle4(height):
    
    for i in range(int(height/2)+1):
        for x in range(i):
            print(" # ", end=' ')
        print("")
    
    res = int((height/2) - 1)
    for i in range(res):
        print(" # ", end=' ')
        res -= 1
        for x in range(res):
            print(" # ", end=' ')
        print("")





























def main():
    #for x in range(5):
    #    print("x = ",x , end = "=>")
    #    for y in range (5):
    #        print("y : ", y , end = ",")
    #        
    #    print("") # just for line break
    
    
    #diagram1()
    
    #yax = int(input("Enter the ammount of columns: "))
    #xax = int(input("Enter the ammount of rows: "))
    #char = input("Enter your desired character: ")
    #diagram2(yax,xax,char)
    
    #triangle1()

    #height = int(input("Enter the height: "))
    #triangle2(height)
    
    #height = int(input("Enter the height: "))
    #triangle3(height)

    height = int(input("Enter the height: "))
    triangle4(height)

if __name__ == "__main__":
    main()