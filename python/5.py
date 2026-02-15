phonebook ={}
#add details in dict
phonebook["priya"]=123456781
phonebook["priyansh"]=123456782
phonebook["panth"]=123456784
phonebook["prjhf"]=123456786
phonebook["neha"]=123456787
print(phonebook)
 #search for a name
name="neha"
if name in phonebook:
    print(phonebook[name])
else :
    print("name did not find")

#update a dict
phonebook['neha']=12346546568
print(phonebook)

#delete a dict
del phonebook['neha']
print(phonebook)

print(sorted(phonebook.items()))



