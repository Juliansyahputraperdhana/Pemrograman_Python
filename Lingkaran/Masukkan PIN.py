# Write code below 💖
print('BANK OF CODÉDEX')  # Header

pin = int(input('Enter your PIN: '))  # Minta PIN pertama kali

# Selama PIN bukan 1234, terus minta input ulang
while pin != 1234:
    pin = int(input('Incorrect PIN. Enter your PIN again: '))

# Kalau PIN sudah benar
print('PIN accepted!')

