
def parse_input(user_input):
    cmd, *args = user_input.split()
    cmd = cmd.strip().lower()
    return cmd, *args


def input_error(func):
    def wrapper(*args, **kwargs):
        try:
            return func(*args, **kwargs)
        except KeyError:
            return"Contact not found"
        except ValueError:
            return "Give me name and phone."
        except IndexError:
            return "Enter correct comand"
    return wrapper()

def add_contact(args, contacts):
    if len(args) != 2:
        raise ValueError
    name, phone = args
    contacts[name] = phone
    return "contsct added."


def change_contact(args, contacts):
    if len(args) != 2:
        raise ValueError
    name, phone = args
    if name not in contacts:
        raise KeyError
    contacts[name] = phone
    return "Contart updated"


def get_phone(args, contacts):
    if len(args) != 1:
        raise IndexError
    name = args[0]
    return contacts[name]


def show_all(contacts):
    if not contacts:
        return "No contacts seved."
    return "\n".join(f"{name}:{phone}" for name, phone in contacts.items())


def delete_contact(args, contacts):
    name = args[0]
    if name not in contacts:
        raise KeyError
    del contacts[name]
    return "Contact deleted."

def search_contact(args, contacts):
    if not args:
        return "Enter search query."
    query = ' '.join(args).lower()
    results = [f"{n}: {p}" for n, p in contacts.items() if query in n.lower() or query in p]
    return "\n".join(results) if results else "No matches"



def main():
    contacts = {}
    print("Welcome to the assistant bot!")
    
    while True:
        user_input = input("Enter a comand: ")
        command, *args = parse_input(user_input)        
        
        if command in ["close", "exit"]:
            print('Good bye!')
            break 
        
        elif command == "hello":
            print("How can i help you?")
        
        elif command == "add":
            print(add_contact(args,contacts))   
        
        elif command == "change":
            print(change_contact(args, contacts))
        
        elif command == "phone":
            print(get_phone(args, contacts))
        
        elif command == "all":
            print(show_all(contacts))

        elif command == "delete":
            print(delete_contact(args, contacts))
        
        elif command == "search":
            print(search_contact(args, contacts))
        
        elif command == "help":
            print(f"""
            Command:
                hello
                add [name] [phone]
                delete [name]
                phone [name]
                search [text]
                all 
                change [name] [new_phone]
                cloa/exit
""")

        else:
            print("Invalid command.")

if __name__ == "__main__":
    main()