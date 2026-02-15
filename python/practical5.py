#add contacts to the dictionary
phonebook = {}
#add items to the dictionary
phonebook["priya"] = 1234567890
phonebook["neha"] = 89685465487
phonebook["kajal"] = 1234587653
phonebook["neelam"] = 5734542588
#Search for a contact by name
name = "neha"
if name in phonebook:
    print(name , ":",phonebook[name])
else:
    print(name,"notfound")
#Update an existing contact’s number.
phonebook["neelam"] = 6458738719
#delte a contact
del phonebook["neha"]
#Display all contacts in alphabetical order of names
print(sorted(phonebook.items()))
