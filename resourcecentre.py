# ============================================================
# Resource Centre System
# ===========================================================

# Code smell: these single-letter names obscure what each item list contains.
MENU_MIN = 0
MENU_MAX = 5
QUIT = 0
ADD_ITEM = 1
DISPLAY_ITEMS = 2
LOAN_ITEM = 3
RETURN_ITEM = 4
SHOW_COUNTS = 5
TYPE_CAMERA = 1
TYPE_LAPTOP = 2
AVAILABLE = "Yes"
LOANED = "No"

cameras = [
    ["C001", "Nikon COOLPIX L32", AVAILABLE, ""],
    ["C002", "Canon PowerShot A4000 IS", AVAILABLE, ""],
    ["C003", "Olympus TG-6 Tough", AVAILABLE, ""],
]
laptops = [
    ["L001", "Lenovo Yoga Pro 7", AVAILABLE, ""],
    ["L002", "ASUS Vivobook", AVAILABLE, ""],
    ["L003", "HP Pavilion Plus 14", AVAILABLE, ""],
]


# ---- NEW FEATURE: count how many items are available ----
def count_available(items):
    count = 0
    for item in items:
        if item[2] == AVAILABLE:
            count = count + 1
    return count

#======================================
# Todo: Menu options should have names 
#======================================



def menu():
    # Code smell: x is vague, and the menu bounds/quit value are numeric literals.
    x = -1
    # valid choices are 0 to 4 (0 = Quit)
    while not MENU_MIN <= x <= MENU_MAX:
        print("\n==============================================")
        print("RESOURCE CENTRE SYSTEM:")
        print("1. Add item")
        print("2. Display available items")
        print("3. Loan item")
        print("4. Return item")
        print("5. Show how many items are available")
        print("0. Quit")
        x = int(input("Enter your choice >"))
        if not MENU_MIN <= x <= MENU_MAX:
            print("Invalid choice, please enter again.\n")
    return x


def go():
    # Code smells: this long function handles every menu action; x, t, and d
    # are vague names, and the action branches repeat headers and item selection.
    x = menu()
    while x != QUIT:

        if x == ADD_ITEM:
            print("")
            print("==============================================")
            print("Add an item")
            print("==============================================")
            # Code smells: this selection block is repeated in loan and return,
            # and the item-type choices below use unexplained numeric literals.
            print("\nItem types:")
            print("1. Digital Camera")
            print("2. Laptop")
            t = int(input("Enter option to select item type >"))
            if t == TYPE_CAMERA:
                tag = input("Enter asset tag >")
                desc = input("Enter description >")
                cameras.append([tag, desc, AVAILABLE, ""])
                print("Digital camera added.")
            elif t == TYPE_LAPTOP:
                tag = input("Enter asset tag >")
                desc = input("Enter description >")
                laptops.append([tag, desc, AVAILABLE, ""])
                print("Laptop added.")
            else:
                print("Invalid item type.")

        elif x == DISPLAY_ITEMS:
            print("")
            print("==============================================")
            print("Display available items")
            print("==============================================")
            for i in cameras:
                if i[2] == AVAILABLE:
                    print(i[0], i[1])
            for i in laptops:
                if i[2] == AVAILABLE:
                    print(i[0], i[1])

        elif x == LOAN_ITEM:
            print("")
            print("==============================================")
            print("Loan an item")
            print("==============================================")
            print("\nItem types:")
            print("1. Digital Camera")
            print("2. Laptop")
            t = int(input("Enter option to select item type >"))
            if t == TYPE_CAMERA:
                for i in cameras:
                    if i[2] == AVAILABLE:
                        print(i[0], i[1])
                tag = input("Enter asset tag >")
                d = input("Enter due date >")
                # Code smell: the loan logic nests loops and conditionals, making it hard to follow.
                for i in cameras:
                    if i[0] == tag:
                        if i[2] == AVAILABLE:
                            i[2] = LOANED
                            i[3] = d
                            print("Camera", tag, "loaned out.")
            elif t == TYPE_LAPTOP:
                for i in laptops:
                    if i[2] == AVAILABLE:
                        print(i[0], i[1])
                tag = input("Enter asset tag >")
                d = input("Enter due date >")
                for i in laptops:
                    if i[0] == tag:
                        if i[2] == AVAILABLE:
                            i[2] = LOANED
                            i[3] = d
                            print("Laptop", tag, "loaned out.")
            else:
                print("Invalid item type.")

        elif x == RETURN_ITEM:
            print("")
            print("==============================================")
            print("Return an item")
            print("==============================================")
            print("\nItem types:")
            print("1. Digital Camera")
            print("2. Laptop")
            t = int(input("Enter option to select item type >"))
            if t == TYPE_CAMERA:
                tag = input("Enter asset tag >")
                for i in cameras:
                    if i[0] == tag:
                        i[2] = AVAILABLE
                        i[3] = ""
                        print("Camera", tag, "returned.")
            elif t == TYPE_LAPTOP:
                tag = input("Enter asset tag >")
                for i in laptops:
                    if i[0] == tag:
                        i[2] = AVAILABLE
                        i[3] = ""
                        print("Laptop", tag, "returned.")
            else:
                print("Invalid item type.")
        elif x == SHOW_COUNTS:
            print("")
            print("==============================================")
            print("Items available")
            print("==============================================")
            print("Cameras available:", count_available(cameras))
            print("Laptops available:", count_available(laptops))
        else:
            print("Invalid choice.")

        x = menu()

    print("Good bye.")




go()
