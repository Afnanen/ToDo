# mylist = ["eggs","milk","bread"]

# print(mylist) 

# for item in mylist: 
#     print(item)

# mylist.append("soda")
# print(mylist[3]) 

# mylist.remove("eggs")
# print(mylist) 

inventory = ['soda' , 'water' , 'juice']

print("Welcome to the inventory system") 
print("what do you to do") 

quit = False 

while quit ==False: 
    print("1. view list")
    print("2. add to list") 
    print("3. remove from list") 
    print("4. quit") 
    user = input(">") 


    if (user=="4"): 
        print("quit")  
        quit= True 
    
    if (user=="3"): 
       # print("Remove") 
          for item in inventory: 
            print(item, " ", item)
            index+=1 

            value = input("Which item do you want to remove? > ")
            try:
              value = int(value) 
              inventory.remove(inventory[value]) 
            except: 
                try:
                  inventory.remove(value) 
                except:
                    print("not in list")
              
            inventory.remove(inventory[value])

    if (user=="2"): 
        print("Add") 
        add = input("type an item to add > ") 
        inventory.append(add) 

    
    if (user=="1"): 
        print("view") 
        print(inventory) 