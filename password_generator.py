import random
import string

length = int(input("How long should the password be? "))
include_numbers = input("Include numbers? (y/n): ")
include_symbols = input("Include symbols? (y/n): ")

characters = string.ascii_letters

if include_numbers == "y":
    characters += string.digits

if include_symbols == "y":
    characters += string.punctuation

password = ""

for i in range(length):
    password += random.choice(characters)

print("Generated password:", password)