import math     # untuk fungsi akar kuadrat

# input nama dan umur
nama_pengguna = input ("Masukkan nama Anda: ")
print ("Halo," , nama_pengguna)

usia = int (input ("Berapa usia Anda? "))
print ("Usia Anda adalah:" , usia)

# Input sisi a dan b
a = float ( input ("Masukkan panjang sisi a: "))
b = float ( input ("Masukkan panjang sisi b: "))

# hitung sisi miring c
c = math.sqrt(a**2 + b**2)

# Tampilkan hasil
print ( "Panjang sisi miring (c) adalah:" , c)