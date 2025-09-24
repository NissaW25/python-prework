#Plate Stack List
plate_stack = []

#Add Plate function
def add_plate(s):
    if s <= 0:
        print("Oops! Size must be a positive number")
        return
    if len(plate_stack) == 0:
        plate_stack.append(s)
        print("Added first plate!")
        return
    if s > plate_stack[-1]:
        print("Cannot stack plate greater than previous plate :(")
        return
    else:
        plate_stack.append(s)
        print("Added plate :)")

#Print Plate function
def print_plate():
    if len(plate_stack) == 0:
        print("No plates to show :(")
        return
    else:
        print("\n-Plate Stack-:")
        for plate in reversed(plate_stack):
            print(f"{plate}")

#Remove plate function
def remove_plate(c):
    if c <= 0:
        print("Sorry! Enter a positive number")
        return
    if c > len(plate_stack):
        print("Oops! Not enough plates :(")
        return
    for int in range(c):
        removed_plate = plate_stack.pop()
        print("Plate Removed!")

def menu_close():
    print("Goodbye! Until next time ^U^")
    exit(0)

#Menu Options
def menu_options():
    while True:
        print("\n Welcome! ^-^")
        print("\n~~ Plate Stacking ~~")
        print("1. add")
        print("2. print")
        print("3. remove")
        print("4. exit")

        option = input("Choose between options 1 - 4: ")

        if option == "1":
            s = int(input("Enter size of plate (positive number): "))
            add_plate(s)
        elif option == "2":
            print_plate()
        elif option == "3":
            c = int(input("Enter number of plates you want to remove:  "))
            remove_plate(c)
        elif option == "4":
            menu_close()
        else:
            print("Option not available. Please try again.")
    
# Runs menu
menu_options()