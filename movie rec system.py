print("===== Movie Recommendation System =====")
print("Movie Categories:")
print("1. Action")
print("2. Comedy")
print("3. Horror")
print("4. Sports\n")
choice = int(input("Enter your choice(1-4):"))
if choice == 1:
    movies = ["Leo", "Vikram", "Master", "Kaithi", "KGF"]
elif choice == 2:
    movies = ["Jumanji", "Mr. Bean", "The Mask", "Home Alone", "Free Guy"]
elif choice == 3:
    movies = ["The Conjuring", "Annabelle", "Insidious", "The Nun", "It"]
elif choice == 4:
    movies = ["Dangal", "83", "Jersey", "MS Dhoni", "Bhaag Milkha Bhaag"]
else:
    print("Invalid Choice")
    exit()
print("\nAvailable Movies:")
for movie in movies:
    print(movie)
like = input("\nEnter the movie you like: ")
like=like.lower()
found = False
for movie in movies:
    if like == movie.lower():
        found = True
        print("\nRecommended for you:")
        for movie in movies:
            if movie.lower() != like:
                print("-",movie)
        break
if not found:
    print("Movie not found.")
