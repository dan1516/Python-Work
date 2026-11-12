import os
import pickle
 
LOOK_UP = 1
ADD = 2
CHANGE = 3
DELETE = 4
QUIT = 5
 
SCRIPT_DIR = os.path.dirname(os.path.abspath(__file__))
FILENAME = os.path.join(SCRIPT_DIR, 'email.dat')
 
 
def main():
    """Load the emails, run the menu loop, and save after each change."""
    emails = load_emails()
 
    choice = 0
    while choice != QUIT:
        choice = get_user_choice()
 
        if choice == LOOK_UP:
            look_up(emails)
        elif choice == ADD:
            add(emails)
            save_emails(emails)
        elif choice == CHANGE:
            change(emails)
            save_emails(emails)
        elif choice == DELETE:
            delete(emails)
            save_emails(emails)
 
    print('Goodbye!')
 
 
def load_emails():
    """Load and return the saved emails dictionary (or an empty one)."""
    try:
        with open(FILENAME, 'rb') as input_file:
            return pickle.load(input_file)
    except FileNotFoundError:
        return {}
    except EOFError:
        return {}
 
 
def get_user_choice():
    """Display the menu and return a validated choice."""
    print()
    print('Names and Email Addresses')
    print('-------------------------')
    print(f'{LOOK_UP}. Look up an email address')
    print(f'{ADD}. Add a new email address')
    print(f'{CHANGE}. Change an email address')
    print(f'{DELETE}. Delete an email address')
    print(f'{QUIT}. Quit the program')
    print()
 
    while True:
        try:
            choice = int(input('Enter your choice: '))
        except ValueError:
            print('Please enter a number.')
            continue
 
        if LOOK_UP <= choice <= QUIT:
            return choice
 
        print(f'Please enter a number from {LOOK_UP} to {QUIT}.')
 
 
def look_up(emails):
    """Print the email address for a name the user enters, if found."""
    name = input('Enter a name: ').strip()
 
    print(emails.get(name, 'Not found.'))
 
 
def add(emails):
    """Add a new name/address pair if the name isn't already present."""
    name = input('Enter a name: ').strip()
    if name in emails:
        print('That entry already exists.')
    else:
        address = input('Enter the email address: ').strip()
        emails[name] = address
        print(f"'{name}' has been added.")
 
 
def change(emails):
    """Update the address for an existing name."""
    name = input('Enter a name: ').strip()
    if name in emails:
        address = input('Enter the new email address: ').strip()
        emails[name] = address
        print(f"'{name}' has been updated.")
    else:
        print('That name is not found.')
 
 
def delete(emails):
    """Remove a name/address pair."""
    name = input('Enter a name: ').strip()
    if name in emails:
        del emails[name]
        print(f"'{name}' has been deleted.")
    else:
        print('That name is not found.')
 
 
def save_emails(emails):
    """Pickle the emails dictionary to FILENAME."""
    try:
        with open(FILENAME, 'wb') as output_file:
            pickle.dump(emails, output_file)
    except OSError as error:
        print(f"Could not save to '{FILENAME}': {error}")
 
 
if __name__ == '__main__':
    main()