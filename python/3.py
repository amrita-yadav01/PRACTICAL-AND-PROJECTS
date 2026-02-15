shopping_list =[]

enter1=input("enter the 1st item:")
enter2=input("enter the 2nd item:")
enter3=input("enter the 3st item:")
enter4=input("enter the 4st item:")
enter5=input("enter the 5st item:")
enter6=input("enter the 6st item:")

shopping_list.append(enter1)
shopping_list.append(enter2)
shopping_list.append(enter3)
shopping_list.append(enter4)
shopping_list.append(enter5)
shopping_list.append(enter6)

#adding items
print(f"shopping list after adding {shopping_list}")

#remove item
removes=input("enter the item you want to remove:")
if removes in shopping_list:
    shopping_list.remove(removes)
else:
    print("the item is not in the list")

print("the list after removing item",shopping_list)

#sort the list
shopping_list.sort()

print(f"the list after sortting the list{shopping_list}")

