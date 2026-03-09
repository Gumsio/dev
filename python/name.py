name = "maciej kowalski"
print(name.title())

name = "Krzysztof Krawczyk"
print(name.upper())
print(name.lower())

first_name = "karol"
second_name = "wojtyla"
full_name = f"{first_name} {second_name}"

print("Hello " + full_name.title() + "!")
print(f"Hello {full_name.title()}!")

print("\ttrytytka")
print("\ntrytytka")

language = "python "
print(language.rstrip()) #<--- rstrip() usuwa nadmiarowe przerwy po prawej stronie ostatniego wyrazu w stringu

url_adress = "https://youtube.com"
simple_url_adress = url_adress.removeprefix("https://")
print(simple_url_adress)