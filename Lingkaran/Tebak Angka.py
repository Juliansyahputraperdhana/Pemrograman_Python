guess = 0
tries = 0  # Inisialisasi variabel tries dengan nilai 0

# Tambahkan kondisi kedua ke while loop menggunakan 'and'
# Misalnya, kita batasi percobaan maksimal 3 kali
while guess != 6 and tries < 3: # tries < 3 berarti percobaan ke-0, 1, dan 2
    guess = int(input("Guess the number: "))
    tries = tries + 1 # Tambahkan 1 ke tries setiap kali pengguna menebak

# Setelah keluar dari loop, periksa mengapa loop berakhir
if guess == 6:
    print("You got it!")
else:
    print("You ran out of tries! The number was 6.")