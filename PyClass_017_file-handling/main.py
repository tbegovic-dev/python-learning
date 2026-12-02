"""
Please make a function that will accept a list of names and then append that data from
list into trifData.txt

"""
def listAppender(data):
    text = open("trifData.txt", "a")
    for x in range(len(data)):
        if x == 0:
            line = f"name{x+1}:" + data[x]
        elif x != 0:
            line = "\n" + f"name{x+1}:" + data[x]
        text.write(line)
        writer.close()


def id_printer(pid):
    edit = open("id_data.txt","w")
    i = 0
    for x in pid:
        info = str(pid[x])
        if i == 0:
            edit.write(str(x + " : "))
            edit.write(info)
        elif i != 0:
            edit.write(str("\n"+x + " : "))
            edit.write(info)
        i += 1

    
def openTester(data):
    writer = open("Data1.txt", "a")
    
    data = input("ENter what do yiou want to save in your diary >> ")
    writer.write(data)
    writer.close()


def main():
    print ("File handling start")
    data = ["Hammas","trif","chiris","joe","Kim"]
    pid = {
        "P001" : ["Hammas",28, "M","Spain"],
        "P002" : ["Trifun",15,"M","Serbia"],
        "P003" : ["James",81,"M","Norway"],
        "P004" : ["Olivia",50,"F","Germany"]
    }
    
    #openTester(data)
    #listAppender(data)
    id_printer(pid)
    
    
    print("Data written successfully! ")

    
    
    
    
if __name__ == "__main__":
    main()