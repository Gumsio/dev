unverified_users = ['kacper', 'marcin', 'monika']
verified_users = []

while unverified_users:
    current_user = unverified_users.pop()
    print("Verifying user: " + current_user)
    verified_users.append(current_user)

print("Following users have been verified:")
for user in verified_users:
    print(user)

pets = ["dog", "goldfish", "cat", "shark", "CAt", "caT", "mouse", "cat"]

for pet in pets[:]:
    if pet.lower() == "cat":
        pets.remove(pet)
print(pets)


responses = {}
while True:
    name = input("What's your name?: ")
    colour = input(f"What's your favourite colour {name}?: ")
    responses[name.lower()] = colour.lower()
    repeat = input("Is there anybody else who would like to take a part in our poll? (yes/no): ")
    if repeat.lower() == "no":
        break

print("\nThis is the result of out poll:\n")
for name, colour in responses.items():
    print(f"{name.title()}s favourite colour is {colour}")