name = input("GIve ur Name: ")

# CASUAL approach
# if name == "Harry" :
#     print("Gryffindor")
    
# elif name == "Hermione" :
#     print("Gryffindor")
    
# elif name == "Ron" :
#     print("Gryffindor")
    
# elif name == "Draco" :
#     print("Slytherin")
    
# else :
#     print("WHO ?")



# MATCH Keyword

match name:
    case "Harry" | "Hermione" | "Ron":          # more Chaining 
        print("Gryffindor")
        
    # case "Ron" :
    #         print("Gryffindor")
            
    case "Draco" :
            print("Slytherin")
            
    case _:
        print("WHO?")