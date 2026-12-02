





def main():
    data = ["apple","banana","cherry","pineapple","orange","kiwi"]
    print(data)
    # whenever satrt range is mention (Included)
    #whenever end range is mentioned its (Excluded)
    print(data[1:4])
    print(data)
    
    data.append("grapes")
    print(data)
    
    data.insert(2,"watermellon")
    print(data)
    people =["kim","joe","hammas"]
    
    data.extend(people)
    print(data)
    
    if "kiwi" in data:
        data.remove("kiwi")
        
    data.pop()
    data.pop(2)
    print(data)
    
    del data[3]
    print(data)
    
    #data.clear()
    #print(data)
    
    print(data[1:2])
    #whenever end range is not mention its till end 
    print(data[1:])
    print(data[:4])
    print(data[-3:-1])
    print(data[-4:-3])
    
    data.sort()
    print(data)



if __name__ == "__main__":
    main()