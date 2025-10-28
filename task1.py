def get_adult_users(users):
    adult_names = []
    for user in users:
        if user["age"] > 18:
            adult_names.append(user["name"])
    return adult_names

if __name__ == "__main__":
    users_list = [
        {"name": "Karthik", "age": 22},
        {"name": "Jai", "age": 16},
        {"name": "Rajan", "age": 19},
        {"name": "Sanjay", "age": 29}
    ]

    result = get_adult_users(users_list)
    print("users older than 18:", result)
