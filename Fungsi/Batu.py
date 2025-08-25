# Write code below 💖

stock_prices = [34.68, 36.09, 34.94, 33.97, 34.68, 35.82, 43.41, 44.29, 44.65, 53.56, 49.85, 48.71, 48.71, 49.94, 48.53, 47.03, 46.59, 48.62, 44.21, 47.21]

def price_at(x):
  """
  Menemukan harga saham pada hari tertentu.
  Parameter:
  x (int): Hari yang ingin diperiksa (1-20).
  """
  # Indeks daftar adalah 0-19, jadi kita kurangi 1 dari nomor hari
  if 1 <= x <= len(stock_prices):
    return stock_prices[x-1]
  else:
    return "Hari tidak valid. Harap masukkan angka antara 1 dan 20."

def max_price(a, b):
  """
  Menemukan harga saham maksimum antara hari a dan hari b.
  Parameter:
  a (int): Hari awal (1-20).
  b (int): Hari akhir (1-20).
  """
  if 1 <= a <= len(stock_prices) and 1 <= b <= len(stock_prices) and a <= b:
    # Menggunakan slicing dan fungsi max() untuk menemukan harga tertinggi
    sub_list = stock_prices[a-1:b]
    return max(sub_list)
  else:
    return "Hari tidak valid. Harap masukkan rentang yang valid (1-20)."

def min_price(a, b):
  """
  Menemukan harga saham minimum antara hari a dan hari b.
  Parameter:
  a (int): Hari awal (1-20).
  b (int): Hari akhir (1-20).
  """
  if 1 <= a <= len(stock_prices) and 1 <= b <= len(stock_prices) and a <= b:
    # Menggunakan slicing dan fungsi min() untuk menemukan harga terendah
    sub_list = stock_prices[a-1:b]
    return min(sub_list)
  else:
    return "Hari tidak valid. Harap masukkan rentang yang valid (1-20)."

# Menguji fungsi-fungsi
print(f"Harga saham pada hari ke-10: ${price_at(10)}")
print(f"Harga saham maksimum dari hari ke-5 hingga hari ke-15: ${max_price(5, 15)}")
print(f"Harga saham minimum dari hari ke-5 hingga hari ke-15: ${min_price(5, 15)}")