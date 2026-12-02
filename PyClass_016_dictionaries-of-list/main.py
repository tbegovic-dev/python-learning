
def id_remover(pid):
    id = input("Enter user id: ")
    if id in pid:
        pid.pop(id)
        print()
        for x in pid:
            print(pid[x])
    else:
        print("couldn't find id")



#function that will find out the average age of the people in pid
def id_avg(pid):
    sumAge=0
    for x in pid:
        sumAge += pid[x][1]
    avgAge = sumAge / len(pid)
    print(avgAge)
    
    

#Please make a function taht will take inpu from user and then add a new perosn in the data.
def id_adder(pid):
    name = input("Enter name: ")
    age = int(input("Enter age: "))
    gender = input("Enter gender: ")
    country = input("Enter country: ")
    print()
    key = "P00"+str(len(pid)+1)
    pid[key] = [name,age,gender,country]
    print("List updated")
    return pid
    





#Please make a function that will find out youngest person in given data.
def id_youngest(pid):
    gender = {
        "M" : "male",
        "F" : "female"
    }
    maxAge=0
    for x in pid:
        if pid[x][1] > maxAge:
            maxAge = pid[x][1]
            oldest = pid[x]
    print(f"name: {oldest[0]}",f"age: {oldest[1]}", f"gender: {gender[oldest[2]]}", f"country: {oldest[3]}",sep=", ")



#Please make a function that will print id's of all people and data in a descriptive pattern
def id_printer(pid):
    person = input("Enter a user: ")
    print(pid[person])

def id_printer2(pid):
    for x in pid:
        print("pid:",x)
        print("name:",pid[x][0])
        print("age:",pid[x][1])
        print("gender:",pid[x][2])
        print("country:",pid[x][3],"\n")


def main():
    pid = {
        "P001" : ["Hammas",28, "M","Spain"],
        "P002" : ["Trifun",15,"M","Serbia"],
        "P003" : ["James",81,"M","Norway"],
        "P004" : ["Olivia",50,"F","Germany"]
    }
    #id_printer(pid)
    #id_printer2(pid)
    #id_youngest(pid)
    #pid =id_adder(pid)
    #print(pid)
    #id_adder(pid)
    #id_avg(pid)
    id_remover(pid)

if __name__ == "__main__":
    main()