import sys

##HOMEWORK
def fun4(file_name):
    txt = open(file_name,"r")
    infodict = {}
    for line in txt:
        line = line.strip()
        word1 = ""
        word2 = ""
        count = 0
        for x in line:
            if x != " " and count == 0:
                word1 += x
                count = 0
            
            elif x == " " and count == 0:
                count += 1
            
            elif x == " " and count == 1:
                print("incompatible. file row contains 2+ words")
                sys.exit()
            
            elif x != " " and count == 1:
                word2 += x
                
        infodict[word1] = word2
    return infodict



def fun3(file_name,result_file_name):
    txt = open(file_name,"r")
    val = 0
    asum = 0
    for line in txt:
        val += 1
        asum += int(line)
    avg = asum / val
    txt2 = open(result_file_name, "w")
    txt2.write(str(round(avg,2)))


def fun2(file_name):
    data = open("data2.txt","r")
    infolist = []
    for line in data:
        line = int(line.strip())
        infolist.append(line)
        print(infolist)
        
    return infolist
    
        





def fun1(file_name):
    
    dataList =[]
    r = open(file_name,"r")
    for line in r:
        line = line.strip()
        dataList.append(line)
        print(line)
    '''
    print(r.readline())
    '''
    print(dataList)



def main():
    #file_name = "data.txt"
    #fun1(file_name)
    #file_name = "data2.txt"
    #data = fun2(file_name)
    #print(data)
    
    #Can you please write a function that will accept a list and calculate avg value of the given list
    # and stores it in a new file called Dataresult.txt 
    #result_file_name = "data_result.txt"
    #file_name = "data2.txt"
    #fun3(file_name,result_file_name)
    #txt = open(result_file_name,"r")
    #print(txt.readline())
    
    file_name = "data3.txt"
    info = fun4(file_name)
    for pair in info:
        print(pair+" >> "+info[pair])
    
    
    
    
    
    
    

if __name__ == '__main__':
    main()