from storage import save_users

def add_user(users):
    while True:
        name = input("Enter name: ").strip()
        if name:
            break
        print("Name cannot be empty")

    while True:
        try:
            age = int(input("Enter age: "))
            if age >= 0:
                break
            print("Age cannot be negative")
        except ValueError:
            print("Age must be a number")

    users.append({"name": name, "age": age})
    save_users(users)


def delete_user(users):
    name = input("Enter name to delete: ").strip()
    for user in users:
        if user["name"] == name:
            users.remove(user)
            save_users(users)
            print("User removed")
            return
    print("User not found")


def show_users(users):
    if not users:
        print("No users")
        return

    for user in users:
        print(f"Name: {user['name']}, Age: {user['age']}")

