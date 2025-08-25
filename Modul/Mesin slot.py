import random

def play():
  """
  Menjalankan satu putaran permainan mesin slot.
  """
  # Daftar simbol untuk mesin slot
  symbols = ['🍒', '🍇', '🍉', '7️⃣']

  # Memilih tiga simbol acak
  results = random.choices(symbols, k=3)

  # Mencetak hasil putaran
  print("Hasil Anda:")
  print(f"{results[0]} | {results[1]} | {results[2]}")

  # Memeriksa apakah ada jackpot
  # Kondisi ini akan benar jika ketiga item adalah '7️⃣'
  if results[0] == '7️⃣' and results[1] == '7️⃣' and results[2] == '7️⃣':
    print("Jackpot! 💰")
  else:
    print("Terima kasih sudah bermain!")
    
# Program utama
play_again = 'Y'
while play_again.upper() == 'Y':
  play()
  play_again = input("Apakah Anda ingin bermain lagi? (Y/N): ")
  
print("Permainan selesai. Sampai jumpa!")
