Student={
    "name": "John Doe",
   "age": 20,
    "id": "123456",
    "place": "New York"
}
print(Student)
print(Student["name"])
print(Student["age"])
print(Student["id"])
print(Student["place"])
popitem=Student.pop("place")
print(popitem)
popitem=Student.pop("id")
print(popitem)
print(Student)



a={1, 2, 3, 3, 4}
b={4,5,6}
print(a)
a.add(5)
print(a)
a.union(b)
print(b)
print("Union:", a | b)
#a.intersection(b)
#print(a)
print("Intersection:", a & b)
a.pop()


contacts = {
    "xyz": "9876543210",
    "ghf": "9123456780",
    "eyssk": "9988776655"
}

contacts["Sneha"] = "9090909090"
contacts["abc"] = "9000011111"

print("Safe Lookups")
print("----------------")
print("xyz:", contacts.get("xyz", "Contact not found"))       
print("abc:", contacts.get("abc", "Contact not found"))      

print("\nAll Contacts")
print("----------------")

for name, phone in contacts.items():
    print(f"Contact: {name} | Phone: {phone}")





raw_logs = ["ID01", "ID02", "ID01", "ID05", "ID02", "ID08", "ID01"]

unique_users = set(raw_logs)

print("Is ID05 present?:", "ID05" in unique_users)

print("\nCounts Comparison")
print("------------------")
print("Total log entries:", len(raw_logs))
print("Unique users:", len(unique_users))
print("Duplicates removed:", len(raw_logs) - len(unique_users))

print("\nUnique User IDs:")
print(unique_users)




friend_a = {"Python", "Cooking", "Hiking", "Movies"}
friend_b = {"Hiking", "Gaming", "Photography", "Python"}

common_interests = friend_a.intersection(friend_b)
all_interests = friend_a.union(friend_b)

print("Common Interests (Do together):")
print(common_interests)

print("\nAll Interests (Combined list):")
print(all_interests)