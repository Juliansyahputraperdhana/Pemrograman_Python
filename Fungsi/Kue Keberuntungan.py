import random

# Definisi fungsi untuk memberikan keberuntungan acak
def fortune():
  """
  Memberikan salah satu dari delapan keberuntungan yang telah ditentukan
  secara acak.
  """
  # Menggunakan random.randint() untuk menghasilkan angka dari 1 hingga 8
  random_number = random.randint(1, 8)
  
  # Menggunakan if/elif/else untuk mencetak keberuntungan yang sesuai
  if random_number == 1:
    print("Don't pursue happiness – create it.")
  elif random_number == 2:
    print("All things are difficult before they are easy.")
  elif random_number == 3:
    print("The early bird gets the worm, but the second mouse gets the cheese.")
  elif random_number == 4:
    print("Someone in your life needs a letter from you.")
  elif random_number == 5:
    print("Don't just think. Act!")
  elif random_number == 6:
    print("Your heart will skip a beat.")
  elif random_number == 7:
    print("The fortune you search for is in another cookie.")
  else: # Angka 8
    print("Help! I'm being held prisoner in a Chinese bakery!")

# Panggil fungsi fortune() tiga kali untuk melihat hasilnya
print("Keberuntungan pertama:")
fortune()
print("\nKeberuntungan kedua:")
fortune()
print("\nKeberuntungan ketiga:")
fortune()
