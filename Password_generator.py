import random
import string

def generate_password(length, use_digits, use_symbols):
    characters = list(string.ascii_letters)
    password = []

    password.append(random.choice(string.ascii_letters))

    if use_digits:
        password.append(random.choice(string.digits))
        characters += list(string.digits)

    if use_symbols:
        password.append(random.choice(string.punctuation))
        characters += list(string.punctuation)

    remaining_length = length - len(password)

    for _ in range(remaining_length):
        password.append(random.choice(characters))

    random.shuffle(password)
    return ''.join(password)

def main():
    print("Strong Password Generator")
    length = int(input("Enter password length: "))
    use_digits = input("Include numbers? (y/n): ").lower() == 'y'
    use_symbols = input("Include symbols? (y/n): ").lower() == 'y'
    if length < 3:
        print(" Password length should be at least 3")
        return

    password = generate_password(length, use_digits, use_symbols)

    print("\nGenerated Strong Password:", password)

if __name__ == "__main__":
    main()