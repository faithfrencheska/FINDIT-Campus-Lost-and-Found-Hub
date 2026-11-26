lost_items = []
found_items = []
returned_items = []


def add_lost():
    item = input("Enter lost item: ").strip()

    if item:
        lost_items.append(item)
        print("Lost item recorded successfully!")
    else:
        print("Item name cannot be empty.")


def add_found():
    item = input("Enter found item: ").strip()

    if item:
        found_items.append(item)
        print("Found item recorded successfully!")
    else:
        print("Item name cannot be empty.")


def view_items():
    print("\n===== LOST ITEMS =====")
    if len(lost_items) == 0:
        print("No lost items.")
    else:
        for item in lost_items:
            print("-", item)

    print("\n===== FOUND ITEMS =====")
    if len(found_items) == 0:
        print("No found items.")
    else:
        for item in found_items:
            print("-", item)

    print("\n===== RETURNED ITEMS =====")
    if len(returned_items) == 0:
        print("No returned items.")
    else:
        for item in returned_items:
            print("-", item)


def search_item():
    name = input("Enter item to search: ").strip().lower()

    if not name:
        print("Please enter an item name.")
        return

    found = False

    for item in lost_items + found_items + returned_items:
        if name in item.lower():
            print("Item found:", item)
            found = True

    if not found:
        print("Item not found.")


def find_match():
    match = False

    for lost in lost_items:
        for found in found_items:
            if lost.lower() == found.lower():
                print("Possible match:", lost)
                match = True

    if not match:
        print("No matching items found.")


def mark_returned():
    name = input("Enter returned item name: ").strip().lower()

    if not name:
        print("Please enter an item name.")
        return

    for item in found_items:
        if item.lower() == name:
            found_items.remove(item)
            returned_items.append(item)
            print("Item marked as returned!")
            return

    print("Item not found in found items.")


def main():
    while True:
        print("\n==============================")
        print("  FINDIT: CAMPUS LOST-AND-FOUND")
        print("==============================")
        print("1. Add Lost Item")
        print("2. Add Found Item")
        print("3. View All Items")
        print("4. Search Item")
        print("5. Find Match")
        print("6. Mark as Returned")
        print("7. Exit")

        choice = input("\nEnter your choice: ").strip()

        if choice == "1":
            add_lost()
        elif choice == "2":
            add_found()
        elif choice == "3":
            view_items()
        elif choice == "4":
            search_item()
        elif choice == "5":
            find_match()
        elif choice == "6":
            mark_returned()
        elif choice == "7":
            print("Thank you for using FINDIT!")
            break
        else:
            print("Invalid choice! Please try again.")


if __name__ == "__main__":
    main()
