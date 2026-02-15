info = {
    "Name": "aman yadav",
    "marks": 56,
    "job" : "network engineer",
    "qualification" : "graduation",
    "subjects": ["python","DBMS", "DATA"],
    "topic" : ("dict","set")
    }
"""""print(info)
print(info["job"])
print(info['marks'])
info["surname"] = "yadav"
print(info)"""

dict = {
    "name":"amrita yadav",
    "marks":{
        "phy" :56,
        "chem" :67,
        "maths" :45
    }
}
"""print(dict)
print(dict["marks"])
print(dict["marks"]["chem"])"""

print(dict.keys())
print(dict.values())
print((list(dict.items())))
dict.update({"friends": "sapna" , "bestfriend":"sapna"})
print(dict)
