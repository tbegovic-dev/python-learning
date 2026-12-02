
# strings

# function "test1" tht will accept a string and then return the total count of
# lower case characters

def test1(data):
    n = 0
    for x in range(len(data)):
        if data[x] >= 'a' and data[x] <= 'z':
            n += 1
    print(n)



#Please make a function that passwordValidator() that will accpet a string passowrd.
#and then print if the password is valid or not.
#Note a password must fullfill following requirements.
#1) minimm 8 characters
#2) at least 1 digit
#3) at least 1 lower case letter
#4) at last 1 Capital letter
#5) at least 1 special character
#6) No space is allowed

def passwordValidator(data):
    val = False
    for i in range(len(data)):
        if data[i] >= '0' and data[i] <= '9':
            val = True
            if data[i] >= 'a' and data[i] <= 'z':
                val = True
                if data[i] >= 'A' and data[i] <= 'Z':
                    val = True
                    if len(data) >= 8:
                        val = True

    print(val)

def passwordValidator2(data):
    isDigit = False
    isaz = False
    isAZ = False
    isSpace = True
    isSpecific = False
    is8char = False
    
    if len(data) >= 8:
        is8char = True
    
    for i in range(len(data)):
        if data[i] > 'a' and data[i] < 'z':
            isaz = True
        elif data[i] > 'A' and data[i] > 'Z':
            isAZ = True
        elif data[i] > '0' and data[i] < '9':
            isDigit = True
        elif data[i] == ' ':
            isSpace = False
        else:
            isSpecific = True
        
    if isaz == True and isAZ == True and isDigit == True and isSpace == True and isSpecific == True:
        verified = True
        print(verified)
    else:
        verified = False
        print(verified)

#Please write a code that will take accept a striing return 
# it after removing all duplictaes
    
def dupliremover(sdata):
    ndata = ""
    for x in range(len(sdata)):
        isPresent =False
        for y in range(len(ndata)):
            if sdata[x] != ndata[y]:
               isPresent = True
        if isPresent == False:
            ndata += sdata[x]
    print(ndata)

# HOMEWORK: function that will accept a string and return a string of the duplicated elements
def dupliadder(sdata):
    ndata = ''
    for x in range(len(sdata)):
        for y in range(x+1,len(sdata)):
            if sdata[x] == sdata[y]:
                ndata += sdata[y]
            
    print(ndata)

#function that will accept a string and then return the same string after sorting in alphabetical order

def alphasorter(adata):
    for x in range(len(adata)):
        for y in range(x+1,len(adata)):
            if adata[x] > adata[y]:
                val = adata[x]
                adata[x] = adata[y]
                adata[y] = val
    return adata
    


def main():
    data = "Hammas455**sd" # Hams45*d
    sdata = "121hammas"
    adata = [1,5,7,9,4]
    #test1(data)
    #passwordValidator(data)
    #passwordValidator2(data)
    #dupliremover(sdata)
    #dupliadder(sdata)
    ndata = alphasorter(adata)
    print(ndata)
    
    '''
    print(len(name))
    print("")
    for x in range(len(name)) :
        if name[x]  >= 'a' and name[x] <= 'z':
            print(name[x] ," > lower case letter")
        elif name[x] >= 'A' and name[x] <= 'Z':
            print(name[x], ' > upper case letter')
        elif name[x] >= '0' and name[x] <= '9':
            print(name[x], " > digit")
        else:
            print(name[x], " > specific character")'''



if __name__ == "__main__":
    main()