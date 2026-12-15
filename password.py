import secrets
import string


def get_length():
    """Ask the user for a valid password length."""
    while True:
        try:
            length = int(input("Enter desired password length (min 4): "))
            if length < 4:
                print("Length must be at least 4.")
                continue
            return length
        except ValueError:
            print("Please enter a valid number.")


def get_complexity():
    """Ask the user for complexity and return the character sets to use."""
    print("\nChoose password complexity:")
    print("  1. Low    - letters only")
    print("  2. Medium - letters + digits")
    print("  3. High   - letters + digits + symbols")

    while True:
        choice = input("Enter 1, 2, or 3: ").strip()
        if choice == "1":
            return [string.ascii_lowercase, string.ascii_uppercase]
        elif choice == "2":
            return [string.ascii_lowercase, string.ascii_uppercase, string.digits]
        elif choice == "3":
            return [string.ascii_lowercase, string.ascii_uppercase,
                    string.digits, string.punctuation]
        print("Invalid choice. Please enter 1, 2, or 3.")


def generate_password(length, char_sets):
    """Generate a password with at least one character from each set."""
    # One guaranteed character from each selected set
    password = [secrets.choice(chars) for chars in char_sets]

    # Fill the remaining length from all selected characters
    all_chars = "".join(char_sets)
    password += [secrets.choice(all_chars) for _ in range(length - len(password))]

    # Shuffle so the guaranteed characters aren't in predictable positions
    secrets.SystemRandom().shuffle(password)
    return "".join(password)


def main():
    print("=== Password Generator ===\n")
    length = get_length()
    char_sets = get_complexity()
    password = generate_password(length, char_sets)
    print(f"\nYour generated password: {password}")


if __name__ == "__main__":
    main()