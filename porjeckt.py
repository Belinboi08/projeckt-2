import os 
os.system("cls")

# Porjeckt.PY: 

# __author__  = "Noel Belin"
# __version__ = "1.0.0"
# __email__   = "noel.belin@elev.ga.ntig.se"

#Färg 
GREEN = '\033[92m'
RED = '\033[91m'
YELLOW = '\033[93m'
BLUE = '\033[94m'
RESET = '\033[0m'

friends_list = ["Mio", "Sion", "Ahmed"]

def show_friends():
    if not friends_list: 
        print(f"{RED}Du har inga vänner i listan.{RESET}")
    else: 
        print(f"{BLUE}Dina vänner:{RESET}")
        for i, friend in enumerate(friends_list, 1):
            print(f"{i}. {friend}")

def add_friend(): 
    # Lägger till en polare i listan
    name = input("Ange namn på vännen: ").strip().title() # Tillagt .strip().title() för att förhindra fel
    if name == "" or name == "/q": 
        return False
    if name in friends_list:
        print(f"{RED}Den här vännen finns redan{RESET}")
    else: 
        friends_list.append(name)
        print(f"{GREEN}{name} har lagts till i din lista{RESET}")
    return True

def remove_friend():
    # tar bort en polare från listan 
    show_friends()
    name = input("Ange namnet på vännen du vill ta bort eller /q för att avsluta: ").strip().title()
    if name == "" or name == "/q": 
        return False
    if name in friends_list: 
        friends_list.remove(name)
        print(f"{GREEN}{name} har tagits bort.{RESET}")
    else: 
        print(f"{RED}Namnet finns inte i listan.{RESET}")
    return True

def edit_friend():
    # ändrar namn på en vän 
    show_friends()
    old_name = input("Ange namnet på vännen du vill ändra (eller /q för att avsluta): ").strip().title()
    if old_name == "" or old_name == "/q":
        return False
    if old_name in friends_list:
        new_name = input("Ange det nya namnet: ").strip().title()
        if new_name == "" or new_name == "/q":
            return False
        if new_name in friends_list:
            print(f"{RED}Det nya namnet finns redan i listan.{RESET}")
        else:
            idx = friends_list.index(old_name)
            friends_list[idx] = new_name
            print(f"{GREEN}{old_name} har ändrats till {new_name}.{RESET}")
    else:
        print(f"{RED}Namnet finns inte i listan.{RESET}")
    return True

def main():
    """Huvudfunktion som kör programmet."""
    print(f"{YELLOW}--- Välkommen till vänlistan! ---{RESET}")
    
    
    show_friends()
    
    print("\nKommandon: visa (v), lägg till (l), ta bort (t), ändra (ä), avsluta (/q)")
    while True:
        command = input("\nVad vill du göra? ").strip().lower()
        if command in ["/q", "avsluta"]:
            print(f"{BLUE}Du har {len(friends_list)} vänner i listan. Hej då!{RESET}")
            break
        elif command == "v":
            show_friends()
        elif command == "l":
            if not add_friend():
                continue
        elif command == "t":
            if not remove_friend():
                continue
        elif command == "ä":
            if not edit_friend():
                continue
        else:
            print(f"{RED}Okänt kommando. Skriv 'visa (v)', 'lägg till (l)', 'ta bort (t)', 'ändra (ä)' eller 'avsluta'.{RESET}")

if __name__ == "__main__":
    main()

# Dokumentation:
# Programmet fungerar bra för att hantera en vänlista. Jag kunde lägga till, ändra och ta bort vänner utan problem.
# Förbättring: Man kan lägga till fler funktioner, t.ex. spara listan till en fil eller hantera dubbleter