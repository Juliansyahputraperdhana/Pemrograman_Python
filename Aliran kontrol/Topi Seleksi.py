# Inisialisasi skor
gryffindor = 0
ravenclaw = 0
hufflepuff = 0
slytherin = 0

# Q1: Dawn or Dusk
print("Q1) Do you like Dawn or Dusk?")
print("  1) Dawn")
print("  2) Dusk")
answer = input("Your answer: ")

if answer == "1":
    gryffindor += 1
    ravenclaw += 1
elif answer == "2":
    hufflepuff += 1
    slytherin += 1

# Q2: Legacy
print("\nQ2) When I’m dead, I want people to remember me as:")
print("  1) The Good")
print("  2) The Great")
print("  3) The Wise")
print("  4) The Bold")
answer = input("Your answer: ")

if answer == "1":
    hufflepuff += 2
elif answer == "2":
    slytherin += 2
elif answer == "3":
    ravenclaw += 2
elif answer == "4":
    gryffindor += 2

# Q3: Favorite Instrument
print("\nQ3) Which kind of instrument most pleases your ear?")
print("  1) The violin")
print("  2) The trumpet")
print("  3) The piano")
print("  4) The drum")
answer = input("Your answer: ")

if answer == "1":
    slytherin += 3
elif answer == "2":
    hufflepuff += 3
elif answer == "3":
    ravenclaw += 3
elif answer == "4":
    gryffindor += 3

# Tentukan rumah tertinggi
house = ""
max_score = max(gryffindor, ravenclaw, hufflepuff, slytherin)

if gryffindor == max_score:
    house = "Gryffindor 🦁"
elif ravenclaw == max_score:
    house = "Ravenclaw 🦅"
elif hufflepuff == max_score:
    house = "Hufflepuff 🦡"
elif slytherin == max_score:
    house = "Slytherin 🐍"

# Tampilkan hasil
print("\n✨ The Sorting Hat has chosen... " + house + "!")