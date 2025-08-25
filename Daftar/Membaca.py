# Write code below 💖

# reading_list.py

# Daftar buku awal
books = [
    'Harry Potter',
    '1984',
    'The Fault in Our Stars',
    'The Mom Test',
    'Life in Code'
]

# Menambahkan 'Pachinko' ke dalam daftar menggunakan .append()
books.append('Pachinko')
print("Daftar buku setelah menambahkan 'Pachinko':")
print(books)

# Menghapus 'The Fault in Our Stars' menggunakan .remove()
books.remove('The Fault in Our Stars')
print("\nDaftar buku setelah menghapus 'The Fault in Our Stars':")
print(books)

# Menghapus '1984' menggunakan .pop()
# Karena '1984' ada di awal daftar (setelah penghapusan sebelumnya),
# kita bisa tentukan indeksnya atau biarkan .pop() menghapus yang terakhir
# Untuk memastikan kita menghapus '1984', kita akan gunakan indeksnya.
# Mari kita cari tahu indeksnya terlebih dahulu, atau jika kita tahu, langsung gunakan.
# Di sini, '1984' sekarang ada di indeks 0 setelah 'Harry Potter' dihapus dari posisi awal,
# jadi kita akan berasumsi '1984' adalah elemen kedua (indeks 1) setelah 'Harry Potter'
# atau lebih mudah, kita bisa mencari indeksnya:
try:
    index_1984 = books.index('1984')
    books.pop(index_1984)
except ValueError:
    print("Buku '1984' tidak ditemukan dalam daftar.")

print("\nDaftar buku yang telah diperbarui setelah membaca:")
print(books)