def main():
    
    data = {
        "Day1" : "Monday",
        "Day2" : "TUESDAy"
        
    } 
    
    data["t1"] = "Trif"
    data["t2"] = "Hammas"
    print(data)
    
    
    for key in data:
        print(key ,"-> ", data[key])
        
       
    for key, value in data.items():
        print(key, ":", value)
    
    
    
    for text in data.keys():
        print(text)
        
    for val in data.values():
        print(val)
        
    data["t1"] = "kyle"
    print(data)
    
    
    #data.pop("t1")
    print(data)
    
    #data.popitem()
    print(data)
    
    del data["t1"]
    
    #del data
    
    print(data)
    data.clear()
    
    data["U1"] ="XYZ"
    print(data)
    
    
    data2 = data.copy()
    print(data2)

    


main()