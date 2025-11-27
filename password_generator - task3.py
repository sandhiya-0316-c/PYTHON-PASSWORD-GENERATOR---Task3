import random
import string

def generate_password(length):
    """
    Generates a strong, random password of the specified length.
    
    The password is guaranteed to contain at least one of each:
    uppercase letter, lowercase letter, digit, and symbol.
    """
    
    # 1. Define the character sets for complexity
    LOWERCASE = string.ascii_lowercase
    UPPERCASE = string.ascii_uppercase
    DIGITS = string.digits
    SYMBOLS = string.punctuation
    
    # Combine all character sets into one pool
    ALL_CHARS = LOWERCASE + UPPERCASE + DIGITS + SYMBOLS
    
    # Ensure the password meets complexity requirements by starting with one of each type
    if length < 4:
        # If the requested length is too short, we can't guarantee all types,
        # so we default to the shortest secure length possible.
        print("\nNote: Minimum complexity requires a length of at least 4. Generating length 4.")
        length = 4
        
    # Start the password with at least one character from each required set
    password_list = [
        random.choice(LOWERCASE),
        random.choice(UPPERCASE),
        random.choice(DIGITS),
        random.choice(SYMBOLS)
    ]
    
    # 2. Fill the rest of the password length from the full character pool
    for _ in range(length - 4):
        password_list.append(random.choice(ALL_CHARS))
        
    # 3. Shuffle the list to randomize the position of the required characters
    random.shuffle(password_list)
    
    # 4. Join the list back into a single string
    password = "".join(password_list)
    
    return password

def main():
    """The main function for the Command-Line Interface."""
    print("==============================================")
    print("    PYTHON SECURE PASSWORD GENERATOR")
    print("==============================================")
    
    while True:
        try:
            # User Input: Prompt for desired length
            length_input = input("Enter the desired password length (4 or more, or 'q' to quit): ").strip()
            
            if length_input.lower() == 'q':
                print("\nThank you for using the Password Generator. Goodbye!")
                break
                
            password_length = int(length_input)
            
            # Input Validation
            if password_length <= 0:
                print("Error: Length must be a positive number.")
                continue
            
            # 2. Generate the Password
            generated_password = generate_password(password_length)
            
            # 3. Display the Password
            print("\n----------------------------------------------")
            print(f"Generated Password (Length {len(generated_password)}):")
            print(f"--> {generated_password}")
            print("----------------------------------------------")
            
        except ValueError:
            print("Invalid input. Please enter a valid number for the length.")
        except Exception as e:
            print(f"An unexpected error occurred: {e}")
            break

# Run the main application loop
if __name__ == "__main__":
    main()