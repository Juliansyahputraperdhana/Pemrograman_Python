# Write code below 💖

# dry.py

# Daftar contoh untuk mendemonstrasikan fungsi-fungsi bawaan
numbers = [15, 23, 7, 42, 10, 31]

# Fungsi 1: print() - Mencetak output ke konsol.
print("Daftar angka awal:", numbers)

# ---

# Fungsi 2: min() - Mengembalikan item dengan nilai terkecil dalam daftar.
angka_terkecil = min(numbers)
print(f"Angka terkecil dalam daftar adalah: {angka_terkecil}")

# ---

# Fungsi 3: max() - Mengembalikan item dengan nilai terbesar dalam daftar.
angka_terbesar = max(numbers)
print(f"Angka terbesar dalam daftar adalah: {angka_terbesar}")

# ---

# Fungsi 4: len() - Mengembalikan jumlah item dalam daftar.
jumlah_item = len(numbers)
print(f"Daftar ini memiliki {jumlah_item} item.")

# ---

# Fungsi 5: sorted() - Mengembalikan daftar baru yang diurutkan dari daftar yang diberikan.
# Daftar asli tidak diubah.
daftar_terurut = sorted(numbers)
print("Daftar setelah diurutkan:", daftar_terurut)

# Perhatikan bahwa daftar asli tetap tidak berubah
print("Daftar asli masih:", numbers)
