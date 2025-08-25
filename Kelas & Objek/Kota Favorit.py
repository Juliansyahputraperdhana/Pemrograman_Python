# Write code below 💖

class City:
  """
  Kelas untuk menyimpan informasi tentang kota.
  """
  def __init__(self, name, country, population, landmarks, nickname="", founded_year=None):
    """
    Menginisialisasi objek City dengan atribut-atribut yang diberikan.
    """
    self.name = name
    self.country = country
    self.population = population
    self.landmarks = landmarks
    self.nickname = nickname  # Bonus atribut: nama panggilan
    self.founded_year = founded_year  # Bonus atribut: tahun didirikan

# Membuat objek untuk kota asal saya (misalnya, Jakarta)
my_hometown = City(
    name="Jakarta",
    country="Indonesia",
    population=10562000,
    landmarks=["Monumen Nasional", "Taman Mini Indonesia Indah", "Kota Tua"],
    nickname="Big Durian",
    founded_year=1527
)

# Membuat objek untuk kota yang selalu ingin saya kunjungi (misalnya, Tokyo)
dream_city = City(
    name="Tokyo",
    country="Japan",
    population=14048000,
    landmarks=["Tokyo Tower", "Shibuya Crossing", "Senso-ji"],
    nickname="The Eastern Capital",
    founded_year=1603
)

# Mencetak atribut dari masing-masing kota untuk verifikasi
print("Informasi tentang Kota Asal Saya:")
print(vars(my_hometown))

print("\nInformasi tentang Kota Impian Saya:")
print(vars(dream_city))