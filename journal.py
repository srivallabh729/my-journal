import datetime
import os

JOURNAL_FILE = "entries.txt"

def add_entry():
    print("\nWhat's on your mind today?")
    entry = input("> ")
    
    timestamp = datetime.datetime.now().strftime("%Y-%m-%d %H:%M")
    
    with open(JOURNAL_FILE, "a") as f:
        f.write(f"\n[{timestamp}]\n{entry}\n")
        f.write("-" * 40 + "\n")
    
    print("✓ Entry saved!\n")

def view_entries():
    if not os.path.exists(JOURNAL_FILE):
        print("\nNo entries yet. Start writing!\n")
        return
    
    with open(JOURNAL_FILE, "r") as f:
        print("\n--- Your Journal ---")
        print(f.read())

def main():
    print("=== My Journal ===")
    
    while True:
        print("1. Add entry")
        print("2. View entries")
        print("3. Quit")
        
        choice = input("\nChoose (1/2/3): ")
        
        if choice == "1":
            add_entry()
        elif choice == "2":
            view_entries()
        elif choice == "3":
            print("Goodbye!")
            break
        else:
            print("Invalid choice, try again.\n")

main()