#Please make a function that will accept the list and then ask user to enter a number 
#and then print if that number does exist in the list or not.

def search(numbers):
    search = int(input("Search for a number: "))
    i = 0
    for x in range(len(numbers)):
        if search == numbers[x]:
            print(f"""input: {search} FOUND in "numbers" """)
        else:
            i += 1
        if i == len(numbers):
            print(f"""input: {search} NOT_FOUND in "numbers" """)
        else:
            pass
            


def search_hammas_version(numbers):
    search = int(input("Search for a number: "))
   
    isFound = False
    for x in range(len(numbers)):
        if search == numbers[x]:
            print(f"""input: {search} FOUND in "numbers" """)
            isFound = True
            break
        
    if isFound == False:
            print(f"""input: {search} NOT_FOUND in "numbers" """)
        











#Please write a code that will calculate and print the product of all numbers from list.

def print_list4(numbers):
    sum = 1
    for x in range(len(numbers)):
        sum *= numbers[x]
    print(sum)
    

#please write a code that will calculate and print the sum of all values inside list.

def print_list3(numbers):
    sum = 0
    for x in range(len(numbers)):
        sum += numbers[x]
    print(sum)




#lists
#Please make a function that will print_list1 all value from list in reverse order
    # range(end) , //0, end-1 , +1
    # range(start , end ) // start , end -1, +1 
    # range ( start , end , step)  // start , end-1 , step
    #for x in range( 30,0 , -1):
    #    print(x)

def print_list2(numbers):
    for x in range(len(numbers)-1,-1,-1):
        print(numbers[x] , end = ', ')


#def print_list1(numbers):
#    for x in range(len(numbers)):    # 0 , 1, 2,3 ,4
#        print(numbers[x])


def main():
    #num = 20
    #numbers = [30,50,23,56,70] # ordered , indexed collection
    #print(numbers[0])
    #print(" the size of list is ", len(numbers))
    #print_list1(numbers)
    
    #numbers = [40,66,12,56,75] 
    #print_list2(numbers)
    
    #numbers = [40,66,12,56,75] 
    #print_list3(numbers)
    
    #numbers = [40,66,12,56,75] 
    #print_list4(numbers)
    
    #numbers = [2,40,66,12,56,75,55,4,80]
    #search_hammas_version(numbers)
    
    numbers = [2,40,66,12,56,75,55,4,80]
    search(numbers)
    
    
    
    
if __name__ == "__main__":
    main()