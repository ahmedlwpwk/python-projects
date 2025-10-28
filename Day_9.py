""" dictionary={
    "ahmed": "I am a penetration tester",
    "fady": "I am an Engineer",
    "ayman": "I am a web developer",
    1:"I am one ",
}

print(dictionary[1])
dictionary["ayman"] = "How are you doing?"
print(dictionary["ayman"])
for key in dictionary:
    print(key)
    print(dictionary[key])
 """







""" student_scores = {
    'Harry': 88,
    'Ron': 78,
    'Hermione': 95,
    'Draco': 75,
    'Neville': 60
}

student_grades = {}

for student in student_scores:
    score = student_scores[student]
    if score >= 91:
        student_grades[student] = "Outstanding"
    elif score >= 81:
        student_grades[student] = "Exceeds Expectations"
    elif score >= 71:
        student_grades[student] = "Acceptable"
    else:
        student_grades[student] = "Fail"

print(student_grades) """
 






""" country={
    "france":["PSG","lille","marsille"],
    "spain":{
        "madrid":"realmadrid",
        "catalonia":"barcelona",
    },  
}
print(country["france"][2])
print(country["spain"]["madrid"])

for key in country:
    print(key)

for key in country:
    print(country[key])

for key2 in country["france"]:
    print(key2)

for key3 in country["spain"]:
    print(country["spain"][key3]) """






""" nested_list=["A","B",["C","D"]]
for i in nested_list:
    print(i)
for i in nested_list[2]:
    print(i)     """







""" order = {
    "starter": {1: "Salad", 2: "Soup"},
    "main": {1: ["Burger", "Fries"], 2: ["Steak"]},
    "dessert": {1: ["Ice Cream"], 2: []},
}
print(order["main"][1][1])
print(order["main"][2][0])
print(order["dessert"][2]) """