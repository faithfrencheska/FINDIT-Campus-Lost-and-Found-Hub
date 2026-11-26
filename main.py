def add_lost():
    print("Add Lost Item")


def add_found():
    print("Add Found Item")


def view_items():
    print("View Items")


def search_item():
    print("Search Item")


def main():
    while True:
        print("\n===== FINDIT =====")
        print("1. Add Lost Item")
        print("2. Add Found Item")
        print("3. View Items")
        print("4. Search Item")
        print("5. Exit")

        choice = input("Choose an option: ").strip()

        if choice == "1":
            add_lost()
        elif choice == "2":
            add_found()
        elif choice == "3":
            view_items()
        elif choice == "4":
            search_item()
        elif choice == "5":
            print("Thank you for using FINDIT!")
            break
        else:
            print("Invalid choice! Please try again.")


if __name__ == "__main__":
    main()
