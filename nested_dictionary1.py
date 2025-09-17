# nested dictionary 

students = {
    "101": {
        "name": "John",
        "age": 20,
       "marks": {
           "Math": 85,
           "Science": 90
       }
    },
    "102": {
        "name": "Jane",
        "age": 22,
        "marks": {
            "Math": 88,
            "Science": 92
        }
    }
}

"""
students = {
    "101": {"name": "Rahul", "age": 20, "marks": {"math": 88, "cs": 92}},
    "102": {"name": "Priya", "age": 21, "marks": {"math": 95, "cs": 89}},
}
"""
# basic loop top level key,value

"""
for sid, info in students.items():
    print(sid, "→", info)
"""
# inside nested dictionary

"""
for sid, info in students.items():
    print("Student ID:", sid)
    for key, value in info.items():
        print(" ", key, ":", value)

"""

# LOOPING THE DEEPEST LEVEL

for sid, info in students.items():
    for key, value in info.items():
        if isinstance(value, dict):   
            for sub_k, sub_v in value.items():
                print(sub_k, ":", sub_v)
        else:
            print(key, ":", value)


print(students["101"]["marks"]["Math"])

print(students.get("101", {}).get("marks", {}).get("Science", 0))


# syntax get(variable, default)

# update values in dictionary dynamically

for sid, info in students.items():
    info["marks"]["Math"] += 5
    info["marks"]["Science"] += 5
              
print(students)
