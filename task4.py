def parse_input(user_input):
    """Розбиває введену команду на команду і аргументи"""
    cmd, *args = user_input.split()
    cmd = cmd.strip().lower()
    return cmd, *args


def add_contact(args, contacts):
    """Додає новий контакт"""
    if len(args) != 2:
        return "Невірний формат. Використовуйте: add Ім’я Телефон"
    name, phone = args
    contacts[name] = phone
    return "Contact added."


def change_contact(args, contacts):
    """Змінює номер телефону для наявного контакту"""
    if len(args) != 2:
        return "Невірний формат. Використовуйте: change Ім’я НовийТелефон"
    name, phone = args
    if name in contacts:
        contacts[name] = phone
        return "Contact updated."
    else:
        return "Contact not found."


def show_phone(args, contacts):
    """Показує номер телефону за ім’ям"""
    if len(args) != 1:
        return "Невірний формат. Використовуйте: phone Ім’я"
    name = args[0]
    if name in contacts:
        return contacts[name]
    else:
        return "Contact not found."


def show_all(contacts):
    """Виводить усі контакти"""
    if not contacts:
        return "No contacts saved."
    result = "\n".join([f"{name}: {phone}" for name, phone in contacts.items()])
    return result


def main():
    contacts = {}
    print("Welcome to the assistant bot!")

    while True:
        user_input = input("Enter a command: ")
        command, *args = parse_input(user_input)

        if command in ["close", "exit"]:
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

        else:
            print("Invalid command.")


if __name__ == "__main__":
    main()
