def main():
        data = ("Hammas","Jay","joe")
        print(data)
        print(data[0])
        print(len(data))
        
        data2 = tuple((12,45,34))
        print(data2)
        
        print(type(data2))
        data2 = list(data2) #step 
        print(type(data2))
        
        data2[1] = 54333
        data2 = tuple(data2)
        print(type(data2))
        
        #Set  unordered, unchangeable , unindexed , unidata

        days = {"Mon","tues","Wed","thurs"} #set 
        people = {"p1": "HAmmas" } # dictionary
        
        days = list(days)
        days[0] = "Sunday"
        days = set(days)
        print(days)
        

if __name__ == "__main__":
    main()