import random
import string

def generate_password(length, use_symbols=True, use_numbers=True):
    chars = string.ascii_letters 
    
    if use_symbols:
        chars += string.punctuation
    if use_numbers:
        chars += string.digits

    password = ''.join(random.choice(chars) for _ in range(length))
    return password

def main():
    print("--- Python Password Generator ---")
    
    try:
        amt = int(input("How many characters long should the password be? "))
        sym = input("Include symbols? (y/n): ").lower() == 'y'
        num = input("Include numbers? (y/n): ").lower() == 'y'

        new_password = generate_password(amt, sym, num)
        print(f"\nYour generated password is: {new_password}")
        
    except ValueError:
        print("Invalid input! Please enter a number for the length.")

if __name__ == "__main__":
    main()

