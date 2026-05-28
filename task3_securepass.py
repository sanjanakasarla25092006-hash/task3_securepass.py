import random
import string

print("=================================")
print("    SECUREPASS GENERATOR")
print("        SK-PASS-26")
print("=================================")

while True:

    print("\nPassword Strength Options")
    print("1. Weak Password")
    print("2. Medium Password")
    print("3. Strong Password")
    print("4. Exit")

    choice = input("Enter your choice (1-4): ")

    if choice == "4":
        print("Thank You For Using SecurePass Generator")
        break

    length = int(input("Enter password length: "))

    if choice == "1":

        characters = string.ascii_lowercase

    elif choice == "2":

        characters = string.ascii_letters + string.digits

    elif choice == "3":

        characters = (
            string.ascii_letters +
            string.digits +
            string.punctuation
        )

    else:
        print("Invalid Choice")
        continue

    password = ""

    for i in range(length):
        password += random.choice(characters)

    print("\nGenerated Password:")
    print(password)