import sys
from pathlib import Path
from colorama import Fore, Style, init

init(autoreset=True)

def print_directory_structure(path, indent=0):
    try:
        for item in path.iterdir():
            if item.is_dir():
                print(" " * indent + Fore.BLUE + f"[DIR] {item.name}")
                print_directory_structure(item, indent + 4)
            else:
                print(" " * indent + Fore.BLUE + f"[DIR] {item.name}")
    except PermissionError:
        print(" " * indent + Fore.RED + "Доступ заборонено.")


if __name__ == "__main__":
    if len(sys.argv) < 2:
        print("Будь ласка, вкажіть шлях до директорії.")
    else:
        directory = Path(sys.argv[1])
        if directory.exists() and directory.is_dir():
            print_directory_structure(directory)
        else:
            print("Невірний шлях або це не директорія.")
