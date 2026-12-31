# students = ["Hermione", "Harry" , "Ron" ,"Draco"]

# houses = ["Gryffindor" , "Gryffindor" , "Gryffindor" ,"Slytherin"]


# using DICTIONARIES

# students = {
#     "Hermione": "Gryffindor" ,
#     "Harry": "Gryffindor" ,
#     "Ron": "Gryffindor" ,
#     "Draco": "Slytherin"
    
# }


# LIST of DICTIONARIES
students = [
    {"name":"Harry" , "house":"Gryffindor" , "patronus":"Stag"},
    {"name":"Ron" , "house":"Gryffindor" , "patronus":"Rat"},
    {"name":"Hermione" , "house":"Gryffindor" , "patronus":"otter"},
    {"name":"Draco" , "house":"Slytherin" , "patronus":None}
    
]

for student in students:
    print(student["name"], student["patronus"], student["house"] , sep=", ")
 
# print(students["Harry"])
# print(students["Draco"])


# lierating over a List
# for s in students:
#     print(s, students[s] , sep="-")



# print(students[0])
# print(students[1])
# print(students[2])

# for student in students:
#     print(student)


# using len() & range()
# for i in range(len(students)):
#     print(i + 1 , students[i])      # gives Numbering