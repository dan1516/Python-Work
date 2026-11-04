def main():

    password = input("Enter a password: ")

    if len(password) < 8:
        print("Password must be at least 8 characters long.")
       

    has_upper = False
    has_lower = False
    has_digit = False

    for ch in password:
        if ch.isupper():
            has_upper = True
        elif ch.islower():
            has_lower = True
        elif ch.isdigit():
            has_digit = True
        

    if not ch.isalnum():
        print("Password must contain at least one uppercase letter, one lowercase letter, and one digit.")
        
    elif not (has_upper and has_lower and has_digit):
        print("Password must contain at least one uppercase letter, one lowercase letter, and one digit.")
        return
    else:
        print("Password is Valid.")

if __name__ == '__main__':
    main()