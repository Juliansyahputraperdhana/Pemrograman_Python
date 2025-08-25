# Write code below 💖

class Pokemon:
  """
  Kelas untuk merepresentasikan Pokemon.
  """
  
  def __init__(self, entry, name, types, description, is_caught=False):
    """
    Menginisialisasi objek Pokemon dengan atribut-atributnya.
    """
    self.entry = entry
    self.name = name
    self.types = types
    self.description = description
    self.is_caught = is_caught
  
  def speak(self):
    """
    Mencetak suara yang dihasilkan Pokemon.
    """
    print(f"{self.name}, {self.name}!")
  
  def display_details(self):
    """
    Mencetak detail Pokemon.
    """
    print(f"Entry Number: {self.entry}")
    print(f"Name: {self.name}")
    print(f"Type: {', '.join(self.types)}")
    print(f"Description: {self.description}")
    if self.is_caught:
      print(f"{self.name} has already been caught!")
    else:
      print(f"{self.name} has not been caught yet!")

# Membuat tiga objek Pokemon
pikachu = Pokemon(
    entry=25,
    name="Pikachu",
    types=["Electric"],
    description="It has small electric sacs on both its cheeks. If threatened, it looses electric charges from the sacs.",
    is_caught=True
)

charmander = Pokemon(
    entry=4,
    name="Charmander",
    types=["Fire"],
    description="A small flame burns at the tip of its tail. The flame is a barometer of its health.",
    is_caught=False
)

squirtle = Pokemon(
    entry=7,
    name="Squirtle",
    types=["Water"],
    description="Squirtle is a turtle-like Pokémon. It has a tough shell on its back.",
    is_caught=True
)

# Menggunakan metode speak() atau display_details() untuk setiap objek
print("--- Pokemon 1 ---")
pikachu.speak()
pikachu.display_details()

print("\n--- Pokemon 2 ---")
charmander.display_details()

print("\n--- Pokemon 3 ---")
squirtle.speak()
squirtle.display_details()