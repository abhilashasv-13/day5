#task1
contacts = {
    "Alice": "1234567890",
    "Bob": "9876543210",
    "Charlie": "5555555555"
}
print("Initial Contacts:", contacts)
contacts["David"] = "1112223333" 
contacts["Alice"] = "9998887777"
existing_contact = contacts.get("Bob", "Contact not found")
non_existing_contact = contacts.get("Eve", "Contact not found")
print("\nSafe Lookups:")
print("Bob's Phone:", existing_contact)
print("Eve's Phone:", non_existing_contact)
print("\nAll Contacts:")
for name, number in contacts.items():
    print(f"Contact: {name} | Phone: {number}")
print("\n\n")
   
#task 2
raw_logs = ["ID01", "ID02", "ID01", "ID05", "ID02", "ID08", "ID01"]
unique_users = set(raw_logs)
is_id05_present = "ID05" in unique_users
print("Is ID05 in unique_users?", is_id05_present)
print("Total log entries:", len(raw_logs))
print("Unique users count:", len(unique_users))
print("Unique Users:", unique_users)   
print("\n\n")

#task3
friend_a = {"Python", "Cooking", "Hiking", "Movies"}
friend_b = {"Hiking", "Gaming", "Photography", "Python"}
shared_interests = friend_a & friend_b
all_interests = friend_a | friend_b
unique_to_a = friend_a - friend_b
print("Shared Interests:", shared_interests)
print("All Interests:", all_interests)
print("Interests Unique to Friend A:", unique_to_a)
    