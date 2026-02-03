from methods import *

FILE_NAME = "test_doc.txt"


def main():
    while True:
        print("\nJournal Manager")
        print("1. Write Entry")
        print("2. Read Entries")
        print("3. Search Entries")
        print("4. Exit")
        
        choice = input("Choose an option (1-4): ")
        
        if choice == '1':
            write_entry(FILE_NAME)
        elif choice == '2':
            entries = read_entries(FILE_NAME)
            print("\nJournal Entries:")
            for entry in entries:
                print(entry)
        elif choice == '3':
            results = search_entries(FILE_NAME)
            print("\nSearch Results:")
            for entry in results:
                print(entry)
        elif choice == '4':
            print("Exiting Journal Manager.")
            break
        else:
            print("Invalid choice. Please try again.")


if __name__ == "__main__":
    main()
