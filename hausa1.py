english_to_hausa = {
    "thank you":"na gode",
    "I am here": "ina nan",
    "God":"allah",
    "animal": "dabba",
"come":"zo"
}

while True:
    print("LANGUAGE TRANSLATOR")
    print("1. Hausa")

    choice = input("Select a language: ")

    if choice == "1":
        dictionary = hausa.english_to_hausa
        break
    else:
        print("Invalid choice. Please try again.")

print("\nENGLISH TO HAUSA TRANSLATION")

for english, translated in dictionary.items():
    print(f"{english} : {translated}")