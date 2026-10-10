prompt = input("Do you want to print the list? Y/N")
geniuses = ["Caden", "Jahlil", "Jeremy", "DJ", "Charles" ]

while (prompt == "Y"):
    for genius in geniuses:
        print(genius)
    prompt = input("Do you want to print the list again? Y/N")
    