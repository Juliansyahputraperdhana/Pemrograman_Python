# Write code below 💖

def distance_to_miles(distance_in_km):
  """
  Mengonversi jarak dari kilometer ke mil.
  """
  # Menggunakan rumus yang diberikan: mil = kilometer / 1.609
  miles = distance_in_km / 1.609
  
  # Mencetak hasil konversi
  print(f"{distance_in_km} kilometer sama dengan {miles:.2f} mil.")

# Panggil fungsi dengan 10000 sebagai argumen
distance_to_miles(10000)
