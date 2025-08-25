# Write code below 💖

# todo.py

# Mendefinisikan daftar todo
todo = [
    '🏦 Get quarters.',
    '🧺 Do laundry.',
    '🌳 Take a walk.',
    '💈 Get a haircut.',
    '🍵 Make some tea.',
    '💻 Complete Lists chapter.',
    '💖 Call mom.',
    '📺 Watch My Hero Academia.'
]

# Mencetak item pertama dan kedua
print("Item pertama:", todo[0])
print("Item kedua:", todo[1])

# Menggunakan pemotongan (slicing) untuk mencetak item ketiga, keempat, dan kelima
print("\nItem ketiga, keempat, dan kelima:")
print(todo[2:5])

# Mencoba mencetak item pada indeks 9 (akan menghasilkan IndexError)
print("\nMencoba mencetak item pada indeks 9:")
try:
    print(todo[9])
except IndexError as e:
    print(f"Terjadi kesalahan: {e}")
    print("Indeks 9 berada di luar jangkauan daftar karena daftar hanya memiliki 8 item (indeks 0 hingga 7).")