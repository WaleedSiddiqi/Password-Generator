import random
print("Welcome to the PyPassword Generator!")
letters = ['a', 'b', 'c', 'd', 'e', 'f', 'g', 'h', 'i', 'j', 'k', 'l', 'm', 'n', 'o', 'p', 'q', 'r', 's', 't', 'u', 'v', 'w', 'x', 'y', 'z']
numbers = ['0', '1', '2', '3', '4', '5', '6', '7', '8', '9']
symbols = ['!', '#', '$', '%', '&', '*', '+']
num_letters = int(input("How many letters do u want?"))
num_numbers = int(input("How many numbers do u want?"))
num_symbols = int(input("How many symbols do u want?"))

password_list = []

for char in range(0, num_letters):
    password_list.append(random.choice(letters))
for char in range(0, num_numbers):
    password_list.append(random.choice(numbers))
for char in range(0, num_symbols):
    password_list.append(random.choice(symbols))

random.shuffle(password_list)
print(f"Your password is {password_list}")

