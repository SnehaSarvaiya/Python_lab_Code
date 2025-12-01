dict1 = {"name": "sneha","age":21,"address":"sagar"}
print(dict1["name"])
print(dict1["age"])
dict1["course"] = "MCA"
print(dict1)
dict1["age"] = 22
print(dict1)
# del_dict1["name"]
# print(dict1)
dict2  = dict1.copy()
print(dict2)
dict1.pop("name")
print(dict1)