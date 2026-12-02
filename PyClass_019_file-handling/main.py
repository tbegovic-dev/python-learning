

def fun1():
    txt = open("txt1.txt", "r")
    info = {}
    for line in txt:
        line = line.strip()
        ID = ''
        name = ''
        age = ''
        gender = ''
        counter = 0
        for x in line:
            if x != ' ' and counter == 0:
                ID += x
            elif x != ' ' and counter == 1:
                name += x
            elif x != ' ' and counter == 2:
                age += x
            elif x != ' ' and counter == 3:
                gender += x
            elif x == ' ':
                counter += 1
            elif x == ' ' and counter > 3:
                print("incompatible source file.\nfile row contains 4+ seperated words.")
        info[ID] = [name, int(age), gender]
    return info
    
def main():
    info = fun1()
    for i in info:
        print(i,info[i])

if __name__ == '__main__':
    main()