#Store users in a list
users = []

#Ask how many users
num_users = int(input("How many users do you want to enter? "))

#Capture information
for i in range(num_users):
    print(f"Enter name")

    name = input("Enter name: ")
    age = int(input("Enter age: "))
    height = float(input("Enter height: "))

    users.append({
        "name": name,
        "age": age,
        "height": height
    })

#Display information
print("\n==== User Information ====")

total_height = 0
tallest_user = users[0]

for user in  users:
    print(f"{user['name']} is {user['age']} years old and {user['height']} cm tall.")

    total_height += user['height']

    #Check tallest user
    if user['height'] > tallest_user['height']:
        tallest_user = user

# Calculate average height
average_height = total_height / num_users

# finale results
print("\n===== Results ====")
print(f"Total combined height: {total_height} cm")
print(f"Average height: {average_height:.2f} cm")
print(f"Tallest user: {tallest_user['name']} ({tallest_user['height']} cm)")
