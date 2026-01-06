from storage import load_users
from users import add_user, delete_user, show_users

def menu(users):
    while True:
        print("\n1. Add user\n2. Show users\n3. Delete user\n4. Exit")
        choice = input("Choose: ")

        if choice == "1":
            add_user(users)
        elif choice == "2":
            show_users(users)
        elif choice == "3":
            delete_user(users)
        elif choice == "4":
            print("Bye!")
            break
        else:
            print("Invalid option")

def main():
    users = load_users()
    menu(users)

if __name__ == "__main__":
    main()

