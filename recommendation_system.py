print("===================================")
print("     MOVIE RECOMMENDATION SYSTEM")
print("===================================")

movies = {
    "Action": ["KGF", "Pushpa", "Salaar", "Leo"],
    "Comedy": ["Jathi Ratnalu", "F2", "MAD", "DJ Tillu"],
    "Romance": ["Sita Ramam", "Hi Nanna", "Geetha Govindam", "Majili"],
    "Horror": ["Virupaksha", "Masooda", "Pizza", "Kanchana"],
    "Sci-Fi": ["Kalki 2898 AD", "Interstellar", "Avatar", "The Matrix"]
}

while True:
    print("\nAvailable Categories:")
    for category in movies:
        print("-", category)

    choice = input("\nEnter your favorite category: ").title()

    if choice in movies:
        print("\nRecommended Movies:")
        for movie in movies[choice]:
            print("✓", movie)
    else:
        print("Sorry! Category not found.")

    again = input("\nDo you want another recommendation? (yes/no): ").lower()

    if again != "yes":
        print("\nThank you for using Movie Recommendation System!")
        break
