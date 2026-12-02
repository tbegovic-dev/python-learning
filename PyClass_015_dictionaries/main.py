#Please make a function that will print if any 2 or more people have same age 
def sameAge(people):
#    equal = False
#    for i in range(len(people)):
#        for x in range(len(people)+1):
#            if people[i] == people[x]:
#                equal = True
#                print("match found")
#                break
#            else:
#                equal = False
#    if equal == False:
#        print("no matches found")






#Please make a function avgOFAge() that will tell us what is the 
#avg age of people
def avgAge(people):
    val = 0
    count = 0
    for name,age in people.items():
        val += age
        count += 1
    avg = val / count
    #avg = round(avg,3)
    print(avg)



#Please make a function Search() that will ask the user to enter a name and then print all of the info
#if person exist otherwise print Invalid User
def search(people):
    user = input("select a user: ")
    if user in people:
        print("Valid User:")
        print("age:",people[user])
    else:
        print("Invalid User")






#Please make a dictionary with people name and Age
#name (key)
#Age (Value)
#minimum 5
#Please make a function called display that will print  all of the names and their age
def display(people):
    #for i in people:
    #    print(i, ":", people[i])
    for i,x in people.items():
        print(i,":",x)
    






#please make a function oldestPerson that will find out the oldest person in the given dictionary
def oldestPerson(people):
    minimuAge = 0
    nameOlder =""
    for name,age in people.items():
        if age > minimuAge:
            minimuAge = age
            nameOlder = name
            
    print("The oldest person is",nameOlder,"age is", minimuAge)



def main():
    people = {
        "Kim": 60,
        "Hammas": 28,
        "Trifun": 75,
        "John": 16,
        "George": 20
    }
    #display(people)
    #oldestPerson(people)
    #search(people)
    #avgAge(people)
    sameAge(people)



if __name__ == "__main__":
    main()