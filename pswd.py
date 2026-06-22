import random
import string


def generate_password(length: int, use_lower: bool = True, use_upper: bool = True, use_digits: bool = True, use_symbols: bool = True) -> str:
    """Generate a random password with the requested character sets."""
    characters = ""
    if use_lower:
        characters += string.ascii_lowercase
    if use_upper:
        characters += string.ascii_uppercase
    if use_digits:
        characters += string.digits
    if use_symbols:
        characters += string.punctuation

    if not characters:
        raise ValueError("At least one character type must be enabled.")
    if length <= 0:
        raise ValueError("Password length must be a positive integer.")

    return "".join(random.choice(characters) for _ in range(length))


def prompt_bool(prompt: str) -> bool:
    while True:
        answer = input(prompt + " (y/n): ").strip().lower()
        if answer in {"y", "yes"}:
            return True
        if answer in {"n", "no"}:
            return False
        print("Please enter 'y' or 'n'.")


if __name__ == "__main__":
    print("Password Generator")
    try:
        length = int(input("Enter desired password length: "))
    except ValueError:
        print("Please enter a valid integer for the password length.")
        raise SystemExit(1)

    use_lower = prompt_bool("Include lowercase letters?")
    use_upper = prompt_bool("Include uppercase letters?")
    use_digits = prompt_bool("Include digits?")
    use_symbols = prompt_bool("Include symbols/punctuation?")

    try:
        password = generate_password(
            length,
            use_lower=use_lower,
            use_upper=use_upper,
            use_digits=use_digits,
            use_symbols=use_symbols,
        )
    except ValueError as exc:
        print(f"Error: {exc}")
        raise SystemExit(1)

    print("\nGenerated password:", password)
