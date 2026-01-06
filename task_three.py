"""A terminal-based assistant bot that allows users to add, change and view contacts"""

def parse_input(user_input: str) -> tuple[str, list[str]]:
    """Function that prepares user input for the next steps"""
    parts = user_input.strip().split()
    if not parts:
        return "", []
    command = parts[0].lower()
    args = parts[1:]
    return command, args

def add_contact(args: list[str], contacts: dict[str, str]) -> str:
    """Function that allows creating and saving a contact with name and phone number"""
    if len(args) != 2:
        return "Usage: add <name> <phone>"
    name, phone = args
    if name in contacts:
        return "Contact already exist. Use change <name> <phone>"
    contacts[name] = phone
    return "Contact added"

def change_contact(args: list[str], contacts: dict[str, str]) -> str:
    """Function that allows changing the phone number of an existing contact"""
    if len(args) != 2:
        return "Usage: change <name> <phone>"
    name, phone = args
    if name not in contacts:
        return "Error: contact not found."
    contacts[name] = phone
    return "Contact updated"

def show_phone(args: list[str], contacts: dict[str, str]) -> str:
    """Shows contact details for a specific name"""
    if len(args) != 1:
        return "Usage: phone <name>"
    name = args[0]
    if name not in contacts:
        return "Error: contact not found."
    return contacts[name]

def show_all(contacts: dict[str, str]) -> str:
    """Function that allows showing all saved contacts"""
    if not contacts:
        return "No contacts saved"
    lines = []
    for name, phone in contacts.items():
        lines.append(f"{name}: {phone}")
    return "\n".join(lines)

def main() -> None:
    """Starts the assistant bot and manages the command processing loop"""
    contacts: dict[str, str] = {}

    print("Welcome to the assistant bot!")
    while True:
        user_input = input("Enter a command: ")
        command, args = parse_input(user_input)

        if command in ("close", "exit"):
            print("Good bye!")
            break
        elif command == "hello":
            print("How can I help you?")
        elif command == "add":
            print(add_contact(args, contacts))
        elif command == "change":
            print(change_contact(args, contacts))
        elif command == "phone":
            print(show_phone(args, contacts))
        elif command == "all":
            print(show_all(contacts))
        elif command == "":
            continue
        else:
            print("Invalid command")

if __name__ == "__main__":
    main()

                                                                                                                   