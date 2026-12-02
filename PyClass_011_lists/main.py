

#please make a function that will accept a list and then take a numebr from user 
#and then print if that number does exist in the list or not.

def list1(data):
    num = int(input("Search: "))
    isfound = False
    for x in range(len(data)):
        if data[x] == num:
            print(f"{num} found")
            isfound = True
    if isfound == False:
        print(f"{num} not found")
    

def sortList(data):
    
    for x in range(len(data)):
        for y in range(x+1, len(data)):
            
            if data[x] > data[y]:
                temp = data[y]
                data[y] = data[x]
                data[x] = temp
    
    print("sorted list :) ")
    print(data)


def sortList2(data):
    
    print("data:        ",data)
    for x in range(len(data)):
        for y in range(x+1, len(data)):
            if data[x] > data[y]:
                temp = data[x]
                data[x] = data[y]
                data[y] = temp
    print("sorted data: ",data)
    
    
#Please make a function that will accept the list and will return a new list after removing 
#duplictaes.




def clearlist(data):
    newdata = []
    for x in range(len(data)):
        n = False
        for y in range(len(newdata)):
            if data[x] == newdata[y]:
                n = True
        if n == False:
            newdata.append(data[x])
    print(newdata)


# Please make a function that will find the largest value in the list

def searchlist2(data):
    n = data[0]
    for x in range(len(data)):
        if data[x] > n:
            n = data[x]
    print(n)





def searchsecond(data):
    print("LIST:",data)
    print("")
    f = data[0]
    for x in range(len(data)):
        if data[x] > f:
            f = data[x]
    print(">> Highest number:     ",f)
    
    n = data[0]
    for y in range(len(data)):
        if data[y] > n and data[y] != f:
            n = data[y]
    print(">> 2nd highest number: ",n)

#please make a function that will accept a list and then return the list after removing all 
#duplictae values.
#note! you are not allowed to make new list.

def popdata(data):
    for x in range(len(data)):
        for y in range(x+1, len(data)):
            if data[y] == data[x]:
                data.pop(y)
                break
    print(data)



#please make a function that will accept a list and then return it after duplicationg it.

def duplicator(data):
    for x in range(len(data)):
        data.append(data[x])
    print(data)
    


def datafreak(data):
    tmp_data = []
    print("LIST(data):     ",data)
    print("")
    
    for x in range(len(data)):
        tmp_data.append(0)
        for y in range(len(data)):
            if data[x] == data[y]:
                tmp_data[x] += 1
    print("LIST(tmp_data): ",tmp_data)
    
    f = tmp_data[0]
    idx = 0
    for x in range(len(tmp_data)):
        if tmp_data[x] > f:
            f = tmp_data[x]
            idx = x
    print("MAX(tmp_data):       ",f)
    print("INDEX.MAX(tmp_data): ",idx)
    
    print("")
    print(f">> DATAFREAK(data): \033[1;31m{data[idx]}\033[0m")
    
    






def namepop(name):
    name2 = ""
    for x in range(len(name)):
        name2 += " "
        for y in range(x+1,len(name)):
            if name[x] == name[y]:
                name[x] = name2[x]
    print(name2)








def main():
    name = "hammas"
    data = [56,40,65,56,26,5,27,90,29,65,52,2,12,87,65]
    #list1(data)
    #sortList(data)
    #sortList2(data)
    #clearlist(data)
    #searchlst2(data)
    #searchsecond(data)
    #popdata(data)
    #duplicator(data)
    datafreak(data)
    


    
    
    
    


if __name__ == "__main__":
    main()