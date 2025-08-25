# Write code below 💖

def add(a, b):
  """
  Menambahkan dua angka.
  """
  return a + b

def subtract(a, b):
  """
  Mengurangi dua angka.
  """
  return a - b

def multiply(a, b):
  """
  Mengalikan dua angka.
  """
  return a * b

def divide(a, b):
  """
  Membagi dua angka.
  """
  # Tambahkan penanganan error untuk pembagian dengan nol
  if b == 0:
    return "Error: Pembagian dengan nol tidak diperbolehkan."
  return a / b

def exp(a, b):
  """
  Menghitung a pangkat b.
  """
  return a ** b

# Menguji fungsi kalkulator
print("Hasil Penjumlahan: 5 + 3 =", add(5, 3))
print("Hasil Pengurangan: 10 - 4 =", subtract(10, 4))
print("Hasil Perkalian: 6 * 7 =", multiply(6, 7))
print("Hasil Pembagian: 20 / 5 =", divide(20, 5))
print("Hasil Eksponen: 2 ^ 3 =", exp(2, 3))
print("Menguji pembagian dengan nol:", divide(10, 0))