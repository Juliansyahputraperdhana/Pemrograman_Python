# Write code below 💖

def welcome():
  """
  Mencetak menu selamat datang untuk drive-thru.
  """
  print("Selamat datang di McDonald's!")
  print("Kami memiliki beberapa item terlaris kami di menu.")
  print("---------- MENU ----------")
  print("1. 🍔 Cheeseburger")
  print("2. 🍟 Fries")
  print("3. 🥤 Soda")
  print("4. 🍦 Ice Cream")
  print("5. 🍪 Cookie")
  print("--------------------------\n")

def get_item(order_number):
  """
  Mengambil nama item menu berdasarkan nomor pesanan.
  """
  # Menu disimpan dalam daftar untuk akses mudah
  menu = [
    '🍔 Cheeseburger',
    '🍟 Fries',
    '🥤 Soda',
    '🍦 Ice Cream',
    '🍪 Cookie'
  ]
  
  # Cek apakah nomor pesanan valid (1-5)
  if 1 <= order_number <= len(menu):
    return menu[order_number - 1]
  else:
    return "Nomor pesanan tidak valid. Mohon pilih dari menu."

# Memanggil fungsi selamat datang
welcome()

# Program utama yang mengambil input pengguna
try:
  order = int(input("Masukkan nomor item yang ingin Anda pesan: "))
  item = get_item(order)
  print(f"\nPesanan Anda: {item}")
except ValueError:
  print("Input tidak valid. Harap masukkan nomor.")