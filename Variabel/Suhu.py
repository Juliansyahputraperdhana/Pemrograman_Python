# =======================
# Bagian 1: Operasi Skor
# =======================
skor = 0 # skor adalah 0
skor = 4 + 3 # skor sekarang 7
skor = 4 - 3 # skor sekarang 1
skor = 4 * 3 # skor sekarang 12
skor = 4 / 3 # skor sekarang 1.3333
skor = 4 % 3 # skor sekarang 1

print ("Nilai skor akhir:" , skor) # Output: 1

# ==============================
# Bagian 2: Harga & Tip makanan
# ==============================
pizza = 2,99
kokas = 0,99

total = pizza + kokas
tip = total * 0,2

print("Jumlah Makanan : $" , total)
print("Tip 20%: $" , tip)

# =======================
# bagian 3: Konversi Suhu
# =======================

# Fahrenheit ke Celsius
fahrenheit = float (input ("Masukkan suhu dalam Fahrenheit "))
celsius = (fahrenheit - 32) / 1.8

print ("Suhu dalam Celsius: ", celsius)