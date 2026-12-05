student = {"name": "Shreya", "age": 22, "college": "ACEIT"}
print(student["name"]) #accessing the value of the key "name"
student["city"] = "Jaipur" #add a new key-value pair
student["age"] = 23  #update the age value
del student["college"] #delete the college key-value pair
print(student) #display the updated dictionary


d = {"name": "Shreya", "age": 22, "city": "Jaipur"}
print(d.values())