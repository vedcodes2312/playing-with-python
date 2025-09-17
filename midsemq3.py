item = []

print("1) insert 2)delete item 3)display 4)exit")

while True:
    choice = int(input("Enter your choice: "))
    match choice:
        case 1:
            element = int(input("Enter the element to insert: "))
            item.append(element)
            print(f"Item {element} inserted.")

        
        case 2:
            if item:
                removed_item = item.pop()
                print(f"Item {removed_item} deleted.")
            else:
                print("List is empty. No item to delete.")

        case 3:
            print("Current items in the list:", item)
# Simple list management program using match-case
# to insert, delete, and display items.

        case 4:
            print("Exiting the program.")
            break

        case _:
            print("Invalid choice. Please try again.")

