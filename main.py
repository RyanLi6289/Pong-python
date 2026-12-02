import dungeon

room_images = "⬛️⬜️🟩🟥"

def check_decision(options: dict, decision: str):
    decision = decision.strip().lower()
    for number, option in options.items():
        if decision == number or decision == option.lower():
            return option
    return None

def main_menu():
    result = ""
    while True:
        menu_options = {
            "1": "Move",
            "2": "Open Inventory", 
            "3": "Rest", 
            "4": "Check Map",
            "5": "Exit"
        }
        for number, name in menu_options.items():
            print(f"{number}. {name}")
        decision = input("Choice: ")
        result = check_decision(menu_options, decision)
        if result != None:
            break
        else:
            print("Invalid choice, try again!")
    return result

def move():
    print("move")

def open_inventory():
    print("open")
    
def rest():
    print("rest")
    
def check_map():
    print("chekc map")
    
def main():
    
    while True:
        choice = main_menu()
        match choice:
            case "Move":
                move()
            case "Open Inventory":
                open_inventory()
            case "Rest":
                 rest()
            case "Check Map":
                check_map()
            case "Exit":
                break

if __name__ == "__main__":
    main()