# Write code below 💖

# Impor variabel pi dari modul math dan method choice dari modul random dengan alias ch
from math import pi
from random import choice as ch

# Daftar planet
planets = [
  'Mercury',
  'Venus',
  'Earth',
  'Mars',
  'Saturn'
]

# Pilih planet secara acak
random_planet = ch(planets)

# Inisialisasi variabel radius
r = 0

# Menetapkan nilai radius berdasarkan planet yang dipilih
if random_planet == 'Mercury':
  r = 2440
elif random_planet == 'Venus':
  r = 6052
elif random_planet == 'Earth':
  r = 6371
elif random_planet == 'Mars':
  r = 3390
elif random_planet == 'Saturn':
  r = 58232
else:
  print("Ups! Terjadi kesalahan.")

# Menghitung luas permukaan bola
area = 4 * pi * r**2

# Mencetak hasilnya, dibulatkan ke dua angka desimal
print(f"Luas permukaan {random_planet} adalah {round(area, 2)} kilometer persegi.")