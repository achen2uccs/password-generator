import secrets
import string

class PasswordGenerator:
    """Generate passwords that include each selected character type."""

    def __init__(self, length=16, uppercase=True, digits=True, symbols=True):
        # Lowercase letters are always included.
        self.character_groups = [string.ascii_lowercase]
        if uppercase:
            self.character_groups.append(string.ascii_uppercase)
        if digits:
            self.character_groups.append(string.digits)
        if symbols:
            self.character_groups.append("!@#$%^&*()-_=+[]{};:,.?")

        if not isinstance(length, int) or isinstance(length, bool):
            raise ValueError("Password length must be a whole number.")
        if length < max(8, len(self.character_groups)) or length > 128:
            raise ValueError("Password length must be between 8 and 128.")
        self.length = length

    def generate(self):
        """Return a password containing every enabled character type."""
        characters = "".join(self.character_groups)

        # Generate again if a selected character type is missing. This keeps
        # all valid passwords equally likely, rather than fixing positions.
        while True:
            password = "".join(secrets.choice(characters) for _ in range(self.length))
            if all(any(char in group for char in password)
                   for group in self.character_groups):
                return password


def ask_yes_no(prompt):
    """Keep asking until the user enters yes or no; default to yes."""
    while True:
        answer = input(prompt + " [Y/N]: ").strip().lower()
        if answer in ("", "y", "yes"):
            return True
        if answer in ("n", "no"):
            return False
        print("Please enter Y or N.")


def ask_length():
    """Read a valid length, using 16 when the user presses Enter."""
    while True:
        answer = input("Password length (8–128, default 16): ").strip()
        try:
            length = int(answer) if answer else 16
            if 8 <= length <= 128:
                return length
        except ValueError:
            pass
        print("Please enter a whole number between 8 and 128.")


def main():
    print("=== Password Generator ===")

    while True:
        length = ask_length()
        uppercase = ask_yes_no("Include uppercase letters?")
        digits = ask_yes_no("Include numbers?")
        symbols = ask_yes_no("Include symbols?")

        generator = PasswordGenerator(length, uppercase, digits, symbols)
        print("\nGenerated password:", generator.generate())

        if not ask_yes_no("Generate another password?"):
            print("Goodbye!")
            break
        print()


if __name__ == "__main__":
    try:
        main()
    except (KeyboardInterrupt, EOFError):
        print("\nGoodbye!")