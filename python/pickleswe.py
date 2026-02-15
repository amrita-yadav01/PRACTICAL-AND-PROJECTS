import pickle
dictionary={"name":"amruta","age":17}
# save to a file
with open("pickle.pkl","wb") as f:
    pickle.dump(dictionary,f)
#load back from the file
with open("pickle.pkl","rb") as f:
    pks=pickle.load(f)

print(pks)

