from hausa1 import english_to_hausa

english_to_Fulfulde= {
")Thank you": "Jaraama",
        "I am here": "Miɗo ɗoo",
        "God": "Alla",
        "Animal": "Nay",
        "Come": "Arɗo"}

while True:
    print("LANGUAGE TRANSLATOR")
    print("1. Fulfulde")

    choice = input("Select a language: ")

    if choice == "1":
        dictionary = fulfude.english_to_fulfulde
        break
    else:
        print("Invalid choice. Please try again.")

print("\nENGLISH TO FULFULDE TRANSLATION")

for english, translated in dictionary.items():
    print(f"{english} : {translated}")